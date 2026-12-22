"""Fast Phase 1 finalizer:
1. SWC true verse-level Book of Mormon speaker/narrator attribution map
2. ECCO-TCP & Evans-TCP (1700-1799) with uppercase-tag-aware parsing + full 15-bin manifest
3. Joseph Smith Jr. sole-scribe holograph top-up (journal-1832-1834 pp 46-106)
"""
from __future__ import annotations

import json
import re
import time
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from bs4 import BeautifulSoup

from bom_stylometry.constants import DERIVED_DIR, EXTERNAL_DIR

HEADERS = {"User-Agent": "bom-stylometry-research/0.1 (reproducible academic stylometry)"}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)


def build_swc_speaker_map() -> dict[str, Any]:
    zpath = EXTERNAL_DIR / "standard_works_corpus" / "scripture-json.zip"
    with zipfile.ZipFile(zpath) as z:
        books = {r["id"]: r for r in json.loads(z.read("book.json").decode("utf-8"))}
        works = {r["id"]: r for r in json.loads(z.read("work.json").decode("utf-8"))}
        bom_work_ids = {wid for wid, w in works.items() if "mormon" in str(w.get("name", "")).lower()}
        print("  [SWC] BoM work IDs:", [(wid, works[wid]["name"]) for wid in bom_work_ids])

        slug_norm = {
            "1 nephi": "1-nephi", "2 nephi": "2-nephi", "jacob": "jacob", "enos": "enos",
            "jarom": "jarom", "omni": "omni", "words of mormon": "words-of-mormon",
            "mosiah": "mosiah", "alma": "alma", "helaman": "helaman",
            "3 nephi": "3-nephi", "4 nephi": "4-nephi", "mormon": "mormon",
            "ether": "ether", "moroni": "moroni",
        }
        bom_book_slugs = {
            bid: slug_norm[b["name"].strip().lower()]
            for bid, b in books.items()
            if b.get("work_id") in bom_work_ids and b["name"].strip().lower() in slug_norm
        }
        chapters = {
            r["id"]: r
            for r in json.loads(z.read("chapter.json").decode("utf-8"))
            if r.get("book_id") in bom_book_slugs
        }
        verses = {
            r["id"]: r
            for r in json.loads(z.read("verse.json").decode("utf-8"))
            if r.get("chapter_id") in chapters and r.get("number") is not None
        }
        # Map word_id -> verse_id (BoM verses only!)
        words_raw = json.loads(z.read("word.json").decode("utf-8"))
        # Pick the primary BoM edition (most verses covered)
        ed_counts = Counter(chapters[verses[w["verse_id"]]["chapter_id"]]["edition_id"] for w in words_raw if w.get("verse_id") in verses)
        if not ed_counts:
            print("  [SWC] No BoM words matched")
            return {"matched": 0}
        primary_ed = ed_counts.most_common(1)[0][0]
        print(f"  [SWC] Primary BoM edition_id={primary_ed}, edition counts={dict(ed_counts)}")

        bom_words: dict[int, int] = {}
        for w in words_raw:
            vid = w.get("verse_id")
            if vid in verses and chapters[verses[vid]["chapter_id"]]["edition_id"] == primary_ed:
                bom_words[int(w["id"])] = vid
        bom_wmin, bom_wmax = min(bom_words), max(bom_words)

        # Build entity_id -> canonical name
        ent_names = json.loads(z.read("entity_name.json").decode("utf-8"))
        ent_label: dict[int, str] = {}
        for r in ent_names:
            eid = int(r["entity_id"])
            nm = str(r.get("name") or r.get("text") or "").strip()
            if nm and (eid not in ent_label or r.get("is_primary") or len(nm) < len(ent_label[eid])):
                ent_label[eid] = nm

        speech_modes = {r["id"]: r["name"] for r in json.loads(z.read("speech_mode.json").decode("utf-8"))}
        sp_speakers: dict[int, list[int]] = {}
        for ss in json.loads(z.read("speech_speaker.json").decode("utf-8")):
            sp_speakers.setdefault(int(ss["speech_id"]), []).append(int(ss["entity_id"]))

        speeches = json.loads(z.read("speech.json").decode("utf-8"))
        # Map verse_id -> Counter of speakers (weighted by word span, preferring Narration/top narrator)
        v_speaker_votes: dict[int, Counter[str]] = {}
        for sp in speeches:
            w0, w1 = sp.get("first_word_id"), sp.get("last_word_id")
            if w0 is None or w1 is None:
                continue
            sid = int(sp["id"])
            sp_eids = sp_speakers.get(sid, [])
            if not sp_eids:
                continue
            sname = ent_label.get(sp_eids[0], "")
            if not sname:
                continue
            # Also track "through_id" (record-keeper/writer) for narration
            mode = speech_modes.get(sp.get("speech_mode_id"), "")
            # Check quickly if range overlaps BoM word IDs
            # Use sorted word ID lookup via simple range scan only if near BoM range
            if w1 < bom_wmin or w0 > bom_wmax:
                continue
            # Sample word IDs belonging to BoM
            hit_vids = set()
            if w1 - w0 <= 4000:
                for wid in range(int(w0), int(w1) + 1):
                    v = bom_words.get(wid)
                    if v is not None:
                        hit_vids.add(v)
            weight = 2 if mode.lower() == "narration" else 1
            for vid in hit_vids:
                v_speaker_votes.setdefault(vid, Counter())[sname] += weight

        speaker_by_key: dict[str, str] = {}
        for vid, cnt in v_speaker_votes.items():
            vr = verses[vid]
            ch = chapters[vr["chapter_id"]]
            bs = bom_book_slugs[ch["book_id"]]
            cn = int(ch["number"])
            vn = int(vr["number"])
            speaker_by_key[f"{bs}|{cn}|{vn}"] = cnt.most_common(1)[0][0]

        out_path = DERIVED_DIR / "bom_swc_speakers.json"
        out_path.write_text(json.dumps(speaker_by_key, indent=1), encoding="utf-8")
        top_sp = Counter(speaker_by_key.values()).most_common(15)
        print(f"  [SWC] Mapped {len(speaker_by_key):,} BoM verses! Top speakers: {top_sp[:10]}")
        return {"matched": len(speaker_by_key), "top_speakers": top_sp}


def _extract_18c_tei(xml_bytes: bytes) -> tuple[str, int | None, str]:
    raw = xml_bytes.decode("utf-8", errors="ignore")
    # Extract publication year from header (case-insensitive for <DATE> / <date> inside <SOURCE>/<SOURCEDESC>)
    head = raw[:12000]
    yr = None
    # Prefer publication statement date over revision history dates!
    for sec_pat in (r"<SOURCEDESC\b.*?</SOURCEDESC>", r"<PUBLICATIONSTMT\b.*?</PUBLICATIONSTMT>", r"<TITLESTMT\b.*?</TITLESTMT>"):
        m = re.search(sec_pat, head, re.I | re.S)
        if m:
            dm = re.search(r"\b(1[67]\d{2})\b", m.group(0))
            if dm:
                yr = int(dm.group(1))
                break
    if yr is None:
        # Fallback: ignore 200x/201x TCP dates
        years = [int(y) for y in re.findall(r"\b(17\d{2})\b", head)]
        if years:
            yr = years[0]

    bm = re.search(r"<BODY\b[^>]*>(.*)</BODY>", raw, re.I | re.S)
    if not bm:
        return "", yr, ""
    body_html = bm.group(1)
    # Strip notes, foreign, bibl, fw, table, figure quickly via regex before text stripping
    body_html = re.sub(r"<(NOTE|FOREIGN|BIBL|FW|FIGURE|TABLE|GAP)\b[^>]*>.*?</\1>", " ", body_html, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", body_html)
    text = text.replace("ſ", "s").replace("&amp;", "and").replace("&nbsp;", " ")
    text = re.sub(r"&[a-zA-Z0-9#]+;", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    tm = re.search(r"<TITLE\b[^>]*>(.*?)</TITLE>", head, re.I | re.S)
    title = re.sub(r"<[^>]+>", " ", tm.group(1)).strip()[:120] if tm else ""
    return text, yr, title


def fetch_18c_tcp(per_bin: int = 16, min_words: int = 4000, max_words: int = 45000) -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "tcp_diachronic"
    texts_dir = out_dir / "texts"
    texts_dir.mkdir(parents=True, exist_ok=True)

    bin_counts: dict[str, int] = {}
    seen_ids: set[str] = set()
    for f in texts_dir.glob("*.txt"):
        parts = f.stem.split("__")
        if len(parts) >= 3:
            seen_ids.add(parts[1])
            bin_counts[parts[0]] = bin_counts.get(parts[0], 0) + 1

    # Grab up to 240 evenly sampled 18c XML URLs across Evans-TCP & ECCO-TCP release subdirs
    candidates: list[tuple[str, str, str]] = []
    for coll, repo, parent in [
        ("Evans-TCP", "Text-Creation-Partnership/Evans-TCP", "evans/XML"),
        ("ECCO-TCP", "Text-Creation-Partnership/ECCO-TCP", "ecco_all/ecco/XML"),
    ]:
        r = SESSION.get(f"https://api.github.com/repos/{repo}/contents/{parent}", timeout=20)
        if r.status_code != 200:
            continue
        subs = [x["name"] for x in r.json() if x.get("type") == "dir"]
        for sub in subs[:10]:
            rs = SESSION.get(f"https://api.github.com/repos/{repo}/contents/{parent}/{sub}", timeout=20)
            if rs.status_code != 200:
                continue
            xmls = [x["path"] for x in rs.json() if x["name"].endswith(".xml")]
            step = max(1, len(xmls) // 25)
            for xp in xmls[::step][:25]:
                candidates.append((coll, repo, xp))
    print(f"  [18c TCP] Queued {len(candidates)} candidate XMLs across Evans-TCP & ECCO-TCP")

    def _fetch_one(item: tuple[str, str, str]) -> tuple[str, str] | None:
        coll, repo, path = item
        tcp_id = Path(path).stem.replace(".P4", "").replace(".P5", "")
        if tcp_id in seen_ids:
            return None
        url = f"https://raw.githubusercontent.com/{repo}/master/{path}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=18)
            if r.status_code != 200 or len(r.content) < 12000:
                return None
            prose, yr, _ = _extract_18c_tei(r.content)
            if yr is None or yr < 1700 or yr > 1799:
                return None
            bstart = (yr // 20) * 20
            bkey = f"{bstart}_{bstart + 19}"
            if bin_counts.get(bkey, 0) >= per_bin + 2:
                return None
            words = re.findall(r"[A-Za-z]+", prose)
            if len(words) < min_words:
                return None
            if len(words) > max_words:
                prose = " ".join(prose.split()[:max_words])
            fname = f"{bkey}__{tcp_id}__{yr}.txt"
            (texts_dir / fname).write_text(prose, encoding="utf-8")
            return bkey, tcp_id
        except Exception:
            return None

    added = 0
    with ThreadPoolExecutor(max_workers=14) as ex:
        futs = [ex.submit(_fetch_one, c) for c in candidates]
        for fut in as_completed(futs):
            res = fut.result()
            if res:
                bk, tid = res
                seen_ids.add(tid)
                bin_counts[bk] = bin_counts.get(bk, 0) + 1
                added += 1
            if all(bin_counts.get(f"{y}_{y+19}", 0) >= per_bin for y in range(1700, 1800, 20)):
                for f in futs:
                    f.cancel()
                break
    print(f"  [18c TCP] Added {added} new 1700-1799 texts")

    # Rebuild authoritative manifest from ALL files on disk
    manifest = []
    final_bins: dict[str, dict[str, int]] = {}
    for f in sorted(texts_dir.glob("*.txt")):
        parts = f.stem.split("__")
        if len(parts) < 3:
            continue
        bkey, tcp_id, yr = parts[0], parts[1], int(parts[2])
        coll = "EEBO-TCP" if tcp_id[0] in ("A", "B") else ("ECCO-TCP" if tcp_id[0] in ("K", "C", "T") else "Evans-TCP")
        wc = len(re.findall(r"[A-Za-z]+", f.read_text(encoding="utf-8", errors="ignore")))
        manifest.append({"tcp_id": tcp_id, "collection": coll, "bin": bkey, "year": yr, "title": tcp_id, "author": "", "words": wc, "file": f.name})
        st = final_bins.setdefault(bkey, {"texts": 0, "words": 0})
        st["texts"] += 1
        st["words"] += wc

    (out_dir / "tcp_selected_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("=== TCP COMPLETE MANIFEST (1500-1799) ===")
    for bk in sorted(final_bins):
        print(f"  {bk}: {final_bins[bk]['texts']:3d} texts | {final_bins[bk]['words']:9,d} words")
    return {"total_texts": len(manifest), "bins": final_bins}


def main() -> None:
    print("=== 1. Building SWC Book of Mormon Speaker Map ===")
    build_swc_speaker_map()
    print("=== 2. Fetching ECCO-TCP & Evans-TCP (1700-1799) ===")
    fetch_18c_tcp(per_bin=16)


if __name__ == "__main__":
    main()
