"""Build Dual Pipelines (A=Raw, B=KJV+Formula Masked), BoM verse metadata
(Claimed Narrator + Mosiah-Priority Dictation Window + Genre), and non-overlapping
1,000 / 2,000 / 5,000-word chunk datasets.

Outputs under data/derived/ (gitignored):
- kjv_masked_spans_earliest.json
- kjv_masked_spans_1830.json
- bom_earliest_verses.jsonl
- bom_1830_verses.jsonl
- chunks_{1000,2000,5000}_{raw,controlled}.parquet
"""
from __future__ import annotations

import csv
import json
import re
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from bom_stylometry.clean.tokenizer import assert_zero_punct, tokenize_zero_punct, tokens_to_str
from bom_stylometry.constants import (
    BOM_1830_DIR,
    BOM_CANONICAL_BOOKS,
    BOM_DICTATION_BOOKS,
    DERIVED_DIR,
    EXTERNAL_DIR,
    PROCESSED_DIR,
    PROCESSED_TEXTS_DIR,
)
from bom_stylometry.kjv_mask.aligner import KJVAligner

# Fallback authoritative narrator mapping by book/chapter range if SWC speaker map
# doesn't cover a verse directly (based on Hardy 2010 / Royal Skousen structural divisions)
_DICTATION_INDEX = {slug: (idx, win) for idx, (slug, _, win) in enumerate(BOM_DICTATION_BOOKS)}


def _infer_narrator_fallback(book_slug: str, chapter: int) -> str:
    if book_slug == "1-nephi":
        return "Nephi"
    if book_slug == "2-nephi":
        if 6 <= chapter <= 10:
            return "Jacob"
        if 12 <= chapter <= 24:
            return "Isaiah"
        return "Nephi"
    if book_slug == "jacob":
        return "Jacob"
    if book_slug == "enos":
        return "Enos"
    if book_slug == "jarom":
        return "Jarom"
    if book_slug == "omni":
        return "Omni_Minor"
    if book_slug == "words-of-mormon":
        return "Mormon"
    if book_slug == "mosiah":
        if 2 <= chapter <= 5:
            return "Benjamin"
        if 9 <= chapter <= 22:
            return "Zeniff_Limhi"
        if 12 <= chapter <= 16:
            return "Abinadi"
        return "Mormon"
    if book_slug == "alma":
        if 5 <= chapter <= 16:
            return "Alma"
        if 17 <= chapter <= 26:
            return "Ammon_Mormon"
        if 29 <= chapter <= 42:
            return "Alma"
        return "Mormon"
    if book_slug == "helaman":
        if 13 <= chapter <= 15:
            return "Samuel_Lamanite"
        return "Mormon"
    if book_slug == "3-nephi":
        if 11 <= chapter <= 28:
            return "Jesus_Christ"
        return "Mormon"
    if book_slug == "4-nephi":
        return "Mormon"
    if book_slug == "mormon":
        return "Mormon" if chapter <= 7 else "Moroni"
    if book_slug == "ether":
        return "Moroni"
    if book_slug == "moroni":
        if chapter in (7, 8, 9):
            return "Mormon"
        return "Moroni"
    return "Unknown"


def _infer_genre(book_slug: str, chapter: int, kjv_words: int, raw_words: int) -> str:
    if raw_words > 0 and kjv_words / raw_words >= 0.5:
        return "biblical_quotation"
    if book_slug == "alma" and 43 <= chapter <= 62:
        return "war_narrative"
    if book_slug == "helaman" and chapter in (1, 2, 4, 11):
        return "war_narrative"
    if book_slug == "3-nephi" and 2 <= chapter <= 4:
        return "war_narrative"
    if book_slug == "mosiah" and 2 <= chapter <= 5:
        return "sermon_discourse"
    if book_slug == "alma" and (5 <= chapter <= 13 or 32 <= chapter <= 34 or 36 <= chapter <= 42):
        return "sermon_discourse"
    if book_slug == "3-nephi" and 12 <= chapter <= 26:
        return "sermon_discourse"
    if book_slug == "2-nephi" and (6 <= chapter <= 10 or 25 <= chapter <= 33):
        return "sermon_discourse"
    if book_slug == "moroni" and chapter in (7, 8, 9, 10):
        return "epistle" if chapter in (8, 9) else "sermon_discourse"
    if book_slug == "alma" and chapter in (54, 56, 57, 58, 60, 61):
        return "epistle"
    if book_slug == "1-nephi" and 8 <= chapter <= 15:
        return "prophetic_vision"
    return "narrative"


def _load_swc_speaker_map() -> dict[tuple[str, int, int], str]:
    """Extract verse-level speaker/narrator mapping from pre-extracted bom_swc_speakers.json,
    normalizing SWC entity aliases to clean canonical speaker names.
    """
    alias = {
        "son of alma": "Alma",
        "brother of nephi": "Jacob",
        "son of lehi": "Nephi",
        "esaias": "Isaiah",
        "king benjamin": "Benjamin",
        "father": "God",
        "descendant of nephi": "Mormon",
        "chosen man of god": "Mormon",
        "lamanite": "Samuel_Lamanite",
        "jesus christ": "Jesus_Christ",
        "christ": "Jesus_Christ",
        "lord": "God",
    }
    mapping: dict[tuple[str, int, int], str] = {}
    pre = DERIVED_DIR / "bom_swc_speakers.json"
    if pre.exists():
        raw = json.loads(pre.read_text(encoding="utf-8"))
        for k, v in raw.items():
            parts = k.split("|")
            if len(parts) == 3 and v:
                vn = str(v).strip()
                norm = alias.get(vn.lower(), vn)
                mapping[(parts[0], int(parts[1]), int(parts[2]))] = norm
        print(f"  [SWC] Loaded {len(mapping):,} verse speaker tags from bom_swc_speakers.json")
        return mapping
    print("  [SWC] bom_swc_speakers.json not found; using structural narrator fallback")
    return mapping


def _build_bom_verses_and_mask(
    edition_label: str,
    chapters_data: list[dict[str, Any]],
    aligner: KJVAligner,
    swc_map: dict[tuple[str, int, int], str],
    out_verses_path: Path,
    out_spans_path: Path,
) -> dict[str, Any]:
    # Build continuous token stream in canonical order for KJV alignment (so cross-verse quotes align cleanly!)
    flat_tokens: list[str] = []
    verse_records: list[dict[str, Any]] = []
    for ch in chapters_data:
        bs = ch["book_slug"]
        bk = ch["book"]
        cnum = int(ch["chapter"])
        for v in ch["verses"]:
            toks = tokenize_zero_punct(v["text"])
            s = len(flat_tokens)
            flat_tokens.extend(toks)
            verse_records.append({
                "book_slug": bs,
                "book": bk,
                "chapter": cnum,
                "verse": int(v["verse"]),
                "raw_start": s,
                "raw_end": len(flat_tokens),
                "tokens_raw": toks,
            })

    # Run KJV 1769 alignment & formula stripping
    spans = aligner.find_quoted_spans(flat_tokens)
    is_kjv = [False] * len(flat_tokens)
    for sp in spans:
        for idx in range(sp["start"], sp["end"]):
            is_kjv[idx] = True

    total_kjv_masked = sum(is_kjv)
    total_formula_occ = 0
    total_formula_words = 0

    # Assign dictation-order index
    dict_pos: dict[tuple[str, int, int], int] = {}
    d_idx = 0
    for bs, _, _ in BOM_DICTATION_BOOKS:
        for vr in verse_records:
            if vr["book_slug"] == bs:
                d_idx += 1
                dict_pos[(bs, vr["chapter"], vr["verse"])] = d_idx

    out_rows: list[dict[str, Any]] = []
    from bom_stylometry.kjv_mask.aligner import strip_formulas

    for vr in verse_records:
        s, e = vr["raw_start"], vr["raw_end"]
        raw_toks = vr["tokens_raw"]
        kjv_flags = is_kjv[s:e]
        kjv_cnt = sum(kjv_flags)
        non_kjv = [t for t, f in zip(raw_toks, kjv_flags) if not f]
        ctrl_toks, fstats = strip_formulas(non_kjv)
        total_formula_occ += fstats["total_occurrences"]
        total_formula_words += fstats["removed_words"]

        key = (vr["book_slug"], vr["chapter"], vr["verse"])
        narrator = swc_map.get(key) or _infer_narrator_fallback(vr["book_slug"], vr["chapter"])
        _, win = _DICTATION_INDEX[vr["book_slug"]]
        genre = _infer_genre(vr["book_slug"], vr["chapter"], kjv_cnt, len(raw_toks))

        row = {
            "edition": edition_label,
            "book_slug": vr["book_slug"],
            "book": vr["book"],
            "chapter": vr["chapter"],
            "verse": vr["verse"],
            "claimed_narrator": narrator,
            "narrator_source": "swc" if key in swc_map else "structural_fallback",
            "dictation_window": win,
            "mosiah_priority_order": dict_pos.get(key, 0),
            "genre": genre,
            "raw_word_count": len(raw_toks),
            "kjv_masked_word_count": kjv_cnt,
            "formula_removed_words": fstats["removed_words"],
            "controlled_word_count": len(ctrl_toks),
            "tokens_raw": tokens_to_str(raw_toks),
            "tokens_controlled": tokens_to_str(ctrl_toks),
        }
        assert_zero_punct(row["tokens_raw"])
        assert_zero_punct(row["tokens_controlled"])
        out_rows.append(row)

    with out_verses_path.open("w", encoding="utf-8") as fp:
        for r in out_rows:
            fp.write(json.dumps(r, ensure_ascii=False) + "\n")

    span_summary = {
        "edition": edition_label,
        "total_raw_words": len(flat_tokens),
        "kjv_spans_count": len(spans),
        "kjv_masked_words": total_kjv_masked,
        "formula_occurrences": total_formula_occ,
        "formula_removed_words": total_formula_words,
        "total_controlled_words": sum(r["controlled_word_count"] for r in out_rows),
        "top_25_spans": sorted(spans, key=lambda x: -x["length"])[:25],
    }
    out_spans_path.write_text(json.dumps(span_summary, indent=2), encoding="utf-8")
    print(
        f"  [Mask:{edition_label}] raw={len(flat_tokens):,} | KJV masked={total_kjv_masked:,} ({len(spans)} spans) "
        f"| formulas={total_formula_occ:,} ({total_formula_words:,} w) | controlled={span_summary['total_controlled_words']:,}"
    )
    return span_summary


def _chunk_non_overlapping(tokens: list[str], chunk_size: int, min_frac: float = 0.75) -> list[tuple[int, int, list[str]]]:
    """Strictly non-overlapping consecutive chunks (zero overlap invariant)."""
    out = []
    n = len(tokens)
    pos = 0
    while pos + chunk_size <= n:
        out.append((pos, pos + chunk_size, tokens[pos : pos + chunk_size]))
        pos += chunk_size
    if n - pos >= int(chunk_size * min_frac):
        out.append((pos, n, tokens[pos:n]))
    return out


def build_all_derived() -> dict[str, Any]:
    aligner = KJVAligner(seed_n=6, max_gap=4, min_span_words=10)
    swc_map = _load_swc_speaker_map()

    # Load Skousen Earliest Text (PRIMARY)
    sk_path = DERIVED_DIR / "skousen_earliest_chapters.json"
    sk_chapters = json.loads(sk_path.read_text(encoding="utf-8"))
    sk_mask = _build_bom_verses_and_mask(
        "skousen_earliest_text_2009",
        sk_chapters,
        aligner,
        swc_map,
        DERIVED_DIR / "bom_earliest_verses.jsonl",
        DERIVED_DIR / "kjv_masked_spans_earliest.json",
    )

    # Load 1830 First Edition (SENSITIVITY)
    ed1830_chapters = []
    for slug, bname in BOM_CANONICAL_BOOKS:
        for cf in sorted((BOM_1830_DIR / slug).glob("*.json"), key=lambda p: int(p.stem)):
            data = json.loads(cf.read_text(encoding="utf-8"))
            ed1830_chapters.append({
                "book_slug": slug,
                "book": bname,
                "chapter": int(cf.stem),
                "verses": data.get("verses", []),
            })
    ed1830_mask = _build_bom_verses_and_mask(
        "ed1830_openscripture",
        ed1830_chapters,
        aligner,
        swc_map,
        DERIVED_DIR / "bom_1830_verses.jsonl",
        DERIVED_DIR / "kjv_masked_spans_1830.json",
    )

    # Load corpus manifest & build non-overlapping 1k/2k/5k chunks for BOTH pipelines
    manifest_csv = PROCESSED_DIR / "corpus_manifest.csv"
    with manifest_csv.open("r", encoding="utf-8") as fp:
        manifest_rows = list(csv.DictReader(fp))

    # Pre-load BoM controlled token stream from bom_earliest_verses.jsonl & bom_1830_verses.jsonl
    def _load_bom_streams(vpath: Path) -> tuple[list[str], list[str]]:
        r_toks, c_toks = [], []
        with vpath.open("r", encoding="utf-8") as fp:
            for line in fp:
                v = json.loads(line)
                if v["tokens_raw"]:
                    r_toks.extend(v["tokens_raw"].split())
                if v["tokens_controlled"]:
                    c_toks.extend(v["tokens_controlled"].split())
        return r_toks, c_toks

    sk_raw, sk_ctrl = _load_bom_streams(DERIVED_DIR / "bom_earliest_verses.jsonl")
    e30_raw, e30_ctrl = _load_bom_streams(DERIVED_DIR / "bom_1830_verses.jsonl")

    # Apply formula stripping to pseudo-biblical & KJV controls in Pipeline B (for fair register control!)
    from bom_stylometry.kjv_mask.aligner import strip_formulas

    # Short-letter/article classes whose individual documents are often < chunk_size are pooled
    # chronologically WITHIN their own class (preserving strict holograph/dictated & early/late Rigdon splits!).
    # Book-length texts and Federalist essays stay strictly per-document for leak-free document-grouped CV.
    POOL_SHORT_CLASSES = {
        "joseph_smith_holograph",
        "joseph_smith_dictated",
        "phelps",
        "rigdon_early",
        "rigdon_late",
        "cowdery",
    }

    chunk_summary = {}
    pooled_sources_meta: dict[str, list[str]] = {}
    for size in (1000, 2000, 5000):
        for pipe in ("raw", "controlled"):
            rows = []
            pooled_buffers: dict[str, dict[str, Any]] = {}
            for m in manifest_rows:
                if m["included_primary"] != "True":
                    continue
                doc_id = m["doc_id"]
                grp = m["group"]
                cls = m["author_class"]
                yr = int(m["year"])
                if cls == "bom_skousen_earliest":
                    toks = sk_raw if pipe == "raw" else sk_ctrl
                elif cls == "bom_1830":
                    toks = e30_raw if pipe == "raw" else e30_ctrl
                else:
                    raw_txt = (PROCESSED_TEXTS_DIR / f"{doc_id}.txt").read_text(encoding="utf-8")
                    toks = tokenize_zero_punct(raw_txt)
                    if pipe == "controlled" and grp in ("pseudo_biblical", "kjv_1769"):
                        toks, _ = strip_formulas(toks)

                if cls in POOL_SHORT_CLASSES:
                    buf = pooled_buffers.setdefault(cls, {
                        "group": grp,
                        "author": m["author"],
                        "holograph_status": m["holograph_status"] == "True",
                        "years": [],
                        "tokens": [],
                        "source_docs": [],
                    })
                    buf["tokens"].extend(toks)
                    buf["years"].append(yr)
                    buf["source_docs"].append(doc_id)
                    continue

                chunks = _chunk_non_overlapping(toks, size, min_frac=0.75)
                for ci, (s, e, ctoks) in enumerate(chunks):
                    cstr = tokens_to_str(ctoks)
                    assert_zero_punct(cstr)
                    rows.append({
                        "doc_id": doc_id,
                        "chunk_id": f"{doc_id}__c{ci:04d}",
                        "group": grp,
                        "author": m["author"],
                        "author_class": cls,
                        "holograph_status": m["holograph_status"] == "True",
                        "year": yr,
                        "tok_start": s,
                        "tok_end": e,
                        "word_count": len(ctoks),
                        "tokens_str": cstr,
                    })

            # Emit non-overlapping chunks for pooled short-letter classes
            for cls, buf in sorted(pooled_buffers.items()):
                if size == 1000 and pipe == "raw":
                    pooled_sources_meta[cls] = buf["source_docs"]
                # Keep full holograph stream even at 5k (at least 1 chunk if >=55%)
                min_f = 0.55 if (cls == "joseph_smith_holograph" and size == 5000) else 0.70
                chunks = _chunk_non_overlapping(buf["tokens"], size, min_frac=min_f)
                avg_yr = round(sum(buf["years"]) / max(len(buf["years"]), 1))
                p_doc_id = f"{cls}__pooled"
                for ci, (s, e, ctoks) in enumerate(chunks):
                    cstr = tokens_to_str(ctoks)
                    assert_zero_punct(cstr)
                    rows.append({
                        "doc_id": p_doc_id,
                        "chunk_id": f"{p_doc_id}__c{ci:04d}",
                        "group": buf["group"],
                        "author": buf["author"],
                        "author_class": cls,
                        "holograph_status": buf["holograph_status"],
                        "year": int(avg_yr),
                        "tok_start": s,
                        "tok_end": e,
                        "word_count": len(ctoks),
                        "tokens_str": cstr,
                    })

            df = pd.DataFrame(rows)
            out_pq = DERIVED_DIR / f"chunks_{size}_{pipe}.parquet"
            df.to_parquet(out_pq, index=False)
            chunk_summary[f"{size}_{pipe}"] = len(df)
            print(f"  [Chunks] {out_pq.name}: {len(df):,} non-overlapping chunks")

    (DERIVED_DIR / "pooled_class_sources.json").write_text(json.dumps(pooled_sources_meta, indent=2), encoding="utf-8")
    return {"skousen_mask": sk_mask, "ed1830_mask": ed1830_mask, "chunks": chunk_summary, "pooled_sources": {k: len(v) for k, v in pooled_sources_meta.items()}}


if __name__ == "__main__":
    build_all_derived()
