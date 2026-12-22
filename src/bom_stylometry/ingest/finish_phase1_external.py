"""Finish Phase 1 external downloads cleanly & fast:
1. Inspect SWC zip remaining tables (speech / speaker / verse) -> build bom_swc_speakers.json
2. Fetch 1700-1799 ECCO-TCP & Evans-TCP XMLs (direct folder API, no recursive tree hang)
3. Rebuild tcp_selected_manifest.json across ALL 15 twenty-year bins (1500-1799)
4. Top up pure sole-scribe Joseph Smith Jr. holographs (journal-1832-1834 pp 46-106 + extra 1832-1839 letters)
"""
from __future__ import annotations

import json
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from bs4 import BeautifulSoup

from bom_stylometry.constants import DERIVED_DIR, EXTERNAL_DIR

HEADERS = {"User-Agent": "bom-stylometry-research/0.1 (reproducible academic stylometry)"}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)


# ---------------------------------------------------------------------------
# 1. Inspect SWC scripture-json.zip & build verse-level BoM narrator/speaker map
# ---------------------------------------------------------------------------
def build_swc_speaker_map() -> dict[str, Any]:
    zpath = EXTERNAL_DIR / "standard_works_corpus" / "scripture-json.zip"
    if not zpath.exists():
        return {"matched": 0}
    with zipfile.ZipFile(zpath) as z:
        names = sorted(z.namelist())
        print("  [SWC] All tables:", [n for n in names if any(k in n for k in ("speech", "speak", "narrat", "verse", "book", "chapter", "entity", "voice", "work", "edition", "segment"))])
        # Build lookup tables
        books = {r["id"]: r for r in json.loads(z.read("book.json").decode("utf-8"))}
        chapters = {r["id"]: r for r in json.loads(z.read("chapter.json").decode("utf-8"))}
        entities = {r["id"]: r for r in json.loads(z.read("entity.json").decode("utf-8"))}
        ent_names = json.loads(z.read("entity_name.json").decode("utf-8"))
        ent_label: dict[Any, str] = {}
        for r in ent_names:
            eid = r.get("entity_id")
            if eid not in ent_label or r.get("is_primary") or r.get("primary"):
                ent_label[eid] = str(r.get("name") or r.get("text") or "").strip()

        print("  [SWC] Sample book:", list(books.values())[0])
        print("  [SWC] Sample chapter:", list(chapters.values())[0])
        speech_files = [n for n in names if "speech" in n.lower()]
        print("  [SWC] Speech files:", speech_files)
        verse_files = [n for n in names if "verse" in n.lower()]
        print("  [SWC] Verse files:", verse_files)

        if "speech.json" not in names or "verse.json" not in names:
            return {"matched": 0, "tables": names}

        speeches = json.loads(z.read("speech.json").decode("utf-8"))
        verses = json.loads(z.read("verse.json").decode("utf-8"))
        print(f"  [SWC] speeches={len(speeches):,} | verses={len(verses):,}")
        if speeches:
            print("  [SWC] Sample speech:", speeches[0])
        if verses:
            print("  [SWC] Sample verse:", verses[0])

        # Build verse_id -> (book_slug, chapter_num, verse_num)
        slug_norm = {
            "1 nephi": "1-nephi", "1-nephi": "1-nephi", "1 ne": "1-nephi",
            "2 nephi": "2-nephi", "2-nephi": "2-nephi", "2 ne": "2-nephi",
            "jacob": "jacob", "enos": "enos", "jarom": "jarom", "omni": "omni",
            "words of mormon": "words-of-mormon", "w of m": "words-of-mormon",
            "mosiah": "mosiah", "alma": "alma", "helaman": "helaman",
            "3 nephi": "3-nephi", "3-nephi": "3-nephi", "3 ne": "3-nephi",
            "4 nephi": "4-nephi", "4-nephi": "4-nephi", "4 ne": "4-nephi",
            "mormon": "mormon", "ether": "ether", "moroni": "moroni",
        }
        v_lookup: dict[Any, tuple[str, int, int]] = {}
        for v in verses:
            ch = chapters.get(v.get("chapter_id"))
            if not ch:
                continue
            bk = books.get(ch.get("book_id"))
            if not bk:
                continue
            bname = str(bk.get("name") or bk.get("title") or bk.get("slug") or "").lower().strip()
            bs = slug_norm.get(bname)
            if not bs:
                continue
            cnum = ch.get("number") or ch.get("chapter_number")
            vnum = v.get("number") or v.get("verse_number")
            if cnum and vnum:
                v_lookup[v["id"]] = (bs, int(cnum), int(vnum))

        # Check speech_verse link table if exists
        speaker_by_key: dict[str, str] = {}
        if "speech_verse.json" in names:
            svs = json.loads(z.read("speech_verse.json").decode("utf-8"))
            sp_map = {s["id"]: s for s in speeches}
            print("  [SWC] speech_verse rows:", len(svs), "sample:", svs[0] if svs else None)
            for sv in svs:
                vid = sv.get("verse_id")
                sp = sp_map.get(sv.get("speech_id"))
                if vid in v_lookup and sp:
                    bs, cn, vn = v_lookup[vid]
                    eid = sp.get("speaker_entity_id") or sp.get("narrator_entity_id") or sp.get("author_entity_id")
                    nm = ent_label.get(eid) or str(sp.get("speaker_name") or "")
                    if nm:
                        speaker_by_key[f"{bs}|{cn}|{vn}"] = nm
        elif speeches and "start_verse_id" in speeches[0]:
            # Map ordered BoM verse list
            v_order = {vid: i for i, vid in enumerate(v_lookup.keys())}
            keys_list = list(v_lookup.keys())
            for sp in speeches:
                sv, ev = sp.get("start_verse_id"), sp.get("end_verse_id")
                if sv in v_order and ev in v_order:
                    i0, i1 = v_order[sv], v_order[ev]
                    if i0 <= i1 and (i1 - i0) < 2000:
                        eid = sp.get("speaker_entity_id") or sp.get("speaker_id")
                        nm = ent_label.get(eid) or str(sp.get("speaker") or "")
                        if nm:
                            for idx in range(i0, i1 + 1):
                                bs, cn, vn = v_lookup[keys_list[idx]]
                                speaker_by_key[f"{bs}|{cn}|{vn}"] = nm

        # Also check book/chapter author fields
        out_path = DERIVED_DIR / "bom_swc_speakers.json"
        out_path.write_text(json.dumps(speaker_by_key, indent=1), encoding="utf-8")
        print(f"  [SWC] Saved {len(speaker_by_key):,} verse speaker mappings -> {out_path.name}")
        return {"matched": len(speaker_by_key)}


# ---------------------------------------------------------------------------
# 2. Fetch 1700-1799 ECCO-TCP & Evans-TCP fast via direct subfolder listing
# ---------------------------------------------------------------------------
def _extract_tei_prose(xml_bytes: bytes) -> tuple[str, int | None, str]:
    soup = BeautifulSoup(xml_bytes, "lxml-xml")
    year = None
    title = ""
    tit = soup.find("title")
    if tit:
        title = tit.get_text(" ", strip=True)[:120]
    for pub in soup.find_all(["publicationStmt", "sourceDesc"]):
        dt = pub.find("date")
        if dt:
            m = re.search(r"\b(1[567]\d{2})\b", dt.get_text(" ", strip=True))
            if m:
                year = int(m.group(1))
                break
    body = soup.find("body")
    if body is None:
        return "", year, title
    for bad in body.find_all(["note", "foreign", "bibl", "fw", "figure", "gap", "table"]):
        bad.decompose()
    txt = body.get_text(" ").replace("ſ", "s")
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt, year, title


def fetch_18c_tcp_and_rebuild_manifest(per_bin: int = 16, min_words: int = 4000, max_words: int = 45000) -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "tcp_diachronic"
    texts_dir = out_dir / "texts"
    texts_dir.mkdir(parents=True, exist_ok=True)

    # Scan existing cached files (EEBO 1500-1699 + any 1700-1799)
    bin_counts: dict[str, int] = {}
    bin_words: dict[str, int] = {}
    seen_ids: set[str] = set()
    for f in texts_dir.glob("*.txt"):
        parts = f.stem.split("__")
        if len(parts) >= 3:
            bkey, tcp_id = parts[0], parts[1]
            seen_ids.add(tcp_id)
            wc = len(re.findall(r"[A-Za-z]+", f.read_text(encoding="utf-8", errors="ignore")))
            bin_counts[bkey] = bin_counts.get(bkey, 0) + 1
            bin_words[bkey] = bin_words.get(bkey, 0) + wc

    # Collect XML paths from small subfolder listings in ECCO-TCP and Evans-TCP
    candidates: list[tuple[str, str, str]] = []  # (coll, repo, path)
    for coll, repo, parent_dir in [
        ("ECCO-TCP", "Text-Creation-Partnership/ECCO-TCP", "ecco_all/ecco/XML"),
        ("Evans-TCP", "Text-Creation-Partnership/Evans-TCP", "evans/XML"),
    ]:
        r = SESSION.get(f"https://api.github.com/repos/{repo}/contents/{parent_dir}", timeout=20)
        if r.status_code != 200:
            print(f"  [{coll}] list parent HTTP {r.status_code}")
            continue
        subs = [x["name"] for x in r.json() if x.get("type") == "dir"]
        print(f"  [{coll}] subdirs={len(subs)}: {subs[:6]}")
        for sub in subs:
            rs = SESSION.get(f"https://api.github.com/repos/{repo}/contents/{parent_dir}/{sub}", timeout=20)
            if rs.status_code != 200:
                continue
            xmls = [x["path"] for x in rs.json() if x["name"].endswith(".xml")]
            # Take up to 40 evenly spaced XMLs per release subfolder
            step = max(1, len(xmls) // 40)
            for xp in xmls[::step][:40]:
                candidates.append((coll, repo, xp))
        print(f"  [{coll}] queued {len([c for c in candidates if c[0]==coll])} candidate XMLs")

    # Fetch 18th-century XMLs concurrently until each 1700-1799 bin has >= per_bin texts
    def _fetch_one(item: tuple[str, str, str]) -> dict[str, Any] | None:
        coll, repo, path = item
        tcp_id = Path(path).stem.replace(".P4", "").replace(".P5", "")
        if tcp_id in seen_ids:
            return None
        url = f"https://raw.githubusercontent.com/{repo}/master/{path}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            if r.status_code != 200 or len(r.content) < 10000:
                return None
            prose, yr, title = _extract_tei_prose(r.content)
            if yr is None or yr < 1700 or yr > 1799:
                return None
            bstart = (yr // 20) * 20
            bkey = f"{bstart}_{bstart + 19}"
            if bin_counts.get(bkey, 0) >= per_bin:
                return None
            words = re.findall(r"[A-Za-z]+", prose)
            if len(words) < min_words:
                return None
            if len(words) > max_words:
                prose = " ".join(prose.split()[:max_words])
                wc = len(re.findall(r"[A-Za-z]+", prose))
            else:
                wc = len(words)
            fname = f"{bkey}__{tcp_id}__{yr}.txt"
            (texts_dir / fname).write_text(prose, encoding="utf-8")
            return {"tcp_id": tcp_id, "collection": coll, "bin": bkey, "year": yr, "title": title, "words": wc, "file": fname}
        except Exception:
            return None

    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(_fetch_one, c) for c in candidates]
        for fut in as_completed(futs):
            res = fut.result()
            if res:
                bk = res["bin"]
                if bin_counts.get(bk, 0) < per_bin:
                    seen_ids.add(res["tcp_id"])
                    bin_counts[bk] = bin_counts.get(bk, 0) + 1
                    bin_words[bk] = bin_words.get(bk, 0) + res["words"]
            if all(bin_counts.get(f"{y}_{y+19}", 0) >= per_bin for y in range(1700, 1800, 20)):
                for f in futs:
                    f.cancel()
                break

    # Rebuild authoritative manifest from ALL files on disk in tcp_diachronic/texts/
    manifest = []
    final_bins: dict[str, dict[str, int]] = {}
    for f in sorted(texts_dir.glob("*.txt")):
        parts = f.stem.split("__")
        if len(parts) < 3:
            continue
        bkey, tcp_id, yr = parts[0], parts[1], int(parts[2])
        coll = "EEBO-TCP" if tcp_id[0] in ("A", "B") else ("ECCO-TCP" if tcp_id[0] in ("K", "C", "T") else "Evans-TCP")
        wc = len(re.findall(r"[A-Za-z]+", f.read_text(encoding="utf-8", errors="ignore")))
        manifest.append({
            "tcp_id": tcp_id, "collection": coll, "bin": bkey, "year": yr,
            "title": tcp_id, "author": "", "words": wc, "file": f.name,
        })
        st = final_bins.setdefault(bkey, {"texts": 0, "words": 0})
        st["texts"] += 1
        st["words"] += wc

    (out_dir / "tcp_selected_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("=== TCP FINAL 1500-1799 BINS ===")
    for bk in sorted(final_bins):
        print(f"  {bk}: {final_bins[bk]['texts']:3d} texts | {final_bins[bk]['words']:9,d} words")
    return {"total_texts": len(manifest), "bins": final_bins}


# ---------------------------------------------------------------------------
# 3. Top up Joseph Smith Jr. sole-scribe holographs (journal 1832-1834 pp 46-106!)
# ---------------------------------------------------------------------------
def top_up_js_holographs() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "joseph_smith_papers"
    jfile = out_dir / "journal-1832-1834_full_v3.json"
    if not jfile.exists():
        return {"skipped": True}
    rec = json.loads(jfile.read_text(encoding="utf-8"))
    if rec["meta"]["fetched_pages"] >= rec["meta"]["total_pages"]:
        return {"already_complete": True, "holo_words": rec["holo_words"]}

    from bom_stylometry.ingest.fetch_jsp_full import _extract_page, _is_js_only, _has_js

    holo_texts = [rec["holo_text"]] if rec["holo_text"] else []
    mix_texts = [rec["mixed_text"]] if rec["mixed_text"] else []
    dict_texts = [rec["dict_text"]] if rec["dict_text"] else []
    added_h, added_d, added_m = 0, 0, 0

    for pno in range(rec["meta"]["fetched_pages"] + 1, rec["meta"]["total_pages"] + 1):
        try:
            rp = SESSION.get(f"https://www.josephsmithpapers.org/paper-summary/journal-1832-1834/{pno}", timeout=20)
            if rp.status_code != 200:
                continue
            tp, sp, _, _ = _extract_page(rp.text)
            if not tp or len(tp.split()) < 8:
                continue
            wc = len(re.findall(r"[A-Za-z]+", tp))
            if _is_js_only(sp):
                holo_texts.append(tp)
                added_h += wc
            elif _has_js(sp):
                mix_texts.append(tp)
                added_m += wc
            else:
                dict_texts.append(tp)
                added_d += wc
            time.sleep(0.18)
        except Exception:
            continue

    rec["holo_text"] = "\n\n".join(holo_texts)
    rec["mixed_text"] = "\n\n".join(mix_texts)
    rec["dict_text"] = "\n\n".join(dict_texts)
    rec["holo_words"] = len(re.findall(r"[A-Za-z]+", rec["holo_text"]))
    rec["mixed_words"] = len(re.findall(r"[A-Za-z]+", rec["mixed_text"]))
    rec["dict_words"] = len(re.findall(r"[A-Za-z]+", rec["dict_text"]))
    rec["meta"]["fetched_pages"] = rec["meta"]["total_pages"]
    rec["meta"]["holo_words"] = rec["holo_words"]
    rec["meta"]["mixed_words"] = rec["mixed_words"]
    rec["meta"]["dict_words"] = rec["dict_words"]
    jfile.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")

    # Compute grand total across all *_full_v3.json
    tot_h = sum(json.loads(p.read_text(encoding="utf-8"))["holo_words"] for p in out_dir.glob("*_full_v3.json"))
    print(f"  [JSP Top-up] journal-1832-1834 added HOLO=+{added_h:,}w, MIX=+{added_m:,}w, DICT=+{added_d:,}w")
    print(f"  [JSP GRAND TOTAL PURE HOLOGRAPH]: {tot_h:,} words")
    return {"added_holo": added_h, "grand_total_holo": tot_h}


def main() -> None:
    print("=== 1. SWC Speaker Map ===")
    build_swc_speaker_map()
    print("=== 2. ECCO/Evans-TCP 1700-1799 + Rebuild Manifest ===")
    fetch_18c_tcp_and_rebuild_manifest(per_bin=16)
    print("=== 3. Top Up Joseph Smith Holographs (journal-1832-1834 pp 46-106) ===")
    top_up_js_holographs()


if __name__ == "__main__":
    main()
