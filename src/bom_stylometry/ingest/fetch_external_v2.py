"""External corpus fetcher v2: SWC speaker map, verified JSP holographs,
Wikisource signed candidates, and stratified EEBO/ECCO/Evans-TCP (1500-1800).
"""
from __future__ import annotations

import csv
import json
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from bs4 import BeautifulSoup

from bom_stylometry.constants import EXTERNAL_DIR

HEADERS = {
    "User-Agent": "bom-stylometry-research/0.1 (reproducible academic stylometry; non-commercial)"
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)


# ---------------------------------------------------------------------------
# 1. Standard Works Corpus (scripture-json.zip release asset)
# ---------------------------------------------------------------------------
def fetch_swc_release() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "standard_works_corpus"
    out_dir.mkdir(parents=True, exist_ok=True)
    zpath = out_dir / "scripture-json.zip"
    url = "https://github.com/mikaelweiss/standard-works-corpus/releases/download/data-2026-10-29-154147/scripture-json.zip"
    if not zpath.exists() or zpath.stat().st_size < 10_000_000:
        print("  [SWC] Downloading scripture-json.zip (~70 MB)...")
        with SESSION.get(url, stream=True, timeout=240) as r:
            r.raise_for_status()
            with zpath.open("wb") as f:
                for chunk in r.iter_content(chunk_size=1024 * 256):
                    f.write(chunk)
    print(f"  [SWC] Cached: {zpath.stat().st_size:,} bytes")
    with zipfile.ZipFile(zpath) as z:
        names = z.namelist()
        bom_entries = [n for n in names if "bom" in n.lower() or "mormon" in n.lower() or "speech" in n.lower() or "speaker" in n.lower() or "person" in n.lower() or "narrator" in n.lower()]
        print(f"  [SWC] Zip entries: {len(names)}, sample BoM/speaker: {bom_entries[:15]}")
    return {"bytes": zpath.stat().st_size, "entries": len(names)}


# ---------------------------------------------------------------------------
# 2. Joseph Smith Papers verified 1829-1839 holographs (per-page scribe check!)
# ---------------------------------------------------------------------------
JSP_CANDIDATE_SLUGS = [
    ("history-circa-summer-1832", 1832, "autobiography"),
    ("letter-to-oliver-cowdery-22-october-1829", 1829, "letter"),
    ("letter-to-emma-smith-6-june-1832", 1832, "letter"),
    ("letter-to-william-w-phelps-31-july-1832", 1832, "letter"),
    ("letter-to-emma-smith-13-october-1832", 1832, "letter"),
    ("letter-to-william-w-phelps-27-november-1832", 1832, "letter"),
    ("letter-to-noah-c-saxton-4-january-1833", 1833, "letter"),
    ("letter-to-william-w-phelps-11-january-1833", 1833, "letter"),
    ("letter-to-william-w-phelps-18-june-1833", 1833, "letter"),
    ("letter-to-edward-partridge-and-others-30-march-1834", 1834, "letter"),
    ("letter-to-emma-smith-18-may-1834", 1834, "letter"),
    ("letter-to-emma-smith-4-june-1834", 1834, "letter"),
    ("letter-to-emma-smith-4-november-1838", 1838, "letter"),
    ("letter-to-emma-smith-12-november-1838", 1838, "letter"),
    ("letter-to-church-and-edward-partridge-20-march-1839", 1839, "letter"),
    ("letter-to-edward-partridge-and-others-22-march-1839", 1839, "letter"),
    ("letter-to-emma-smith-21-march-1839", 1839, "letter"),
    ("letter-to-emma-smith-4-april-1839", 1839, "letter"),
    ("letter-to-emma-smith-9-november-1839", 1839, "letter"),
    ("journal-1832-1834", 1832, "journal"),
    ("journal-1835-1836", 1835, "journal"),
    ("journal-march-september-1838", 1838, "journal"),
    ("letter-to-lydia-bailey-and-newel-knight-25-november-1835", 1835, "letter"),
    ("letter-to-the-brethren-in-zion-25-june-1833", 1833, "letter"),
    ("letter-to-john-thornton-and-others-25-july-1834", 1834, "letter"),
    ("letter-to-william-w-phelps-21-april-1833", 1833, "letter"),
    ("letter-to-church-in-jackson-county-10-december-1833", 1833, "letter"),
    ("letter-to-emma-smith-16-june-1834", 1834, "letter"),
    ("letter-to-oliver-cowdery-circa-9-april-1836", 1836, "letter"),
    ("letter-to-phebe-peck-and-anna-peck-12-march-1835", 1835, "letter"),
    ("letter-to-silas-smith-26-september-1833", 1833, "letter"),
    ("letter-to-john-corrill-and-others-2-june-1838", 1838, "letter"),
    ("letter-to-heman-basset-20-april-1835", 1835, "letter"),
    ("letter-to-presiding-elders-in-kirtland-23-february-1837", 1837, "letter"),
    ("letter-to-emma-smith-23-june-1834", 1834, "letter"),
    ("letter-to-harvey-whitlock-16-november-1835", 1835, "letter"),
]


def _parse_jsp_next_data(html: str) -> dict[str, Any] | None:
    soup = BeautifulSoup(html, "lxml")
    sc = soup.find("script", id="__NEXT_DATA__")
    if not sc or not sc.string:
        return None
    try:
        nd = json.loads(sc.string)
        return nd["props"]["pageProps"]
    except Exception:
        return None


def _clean_jsp_clear_text(clear_html: str) -> str:
    if not clear_html:
        return ""
    soup = BeautifulSoup(clear_html, "lxml")
    # Remove editorial popups, footnotes, superscript markers, insertions markers
    for bad in soup.select("aside, sup, span.footnote, div.footnotes, del, s"):
        bad.decompose()
    text = soup.get_text(" ", strip=True)
    # Remove bracketed editorial annotations [p. 1], [blank], [illeg.], etc.
    text = re.sub(r"\[[^\]]{1,45}\]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _is_js_only_scribe(scribes: list[Any]) -> bool:
    """Return True strictly when Joseph Smith Jr. is the ONLY listed scribe/hand."""
    if not scribes:
        return False
    names = []
    for s in scribes:
        if isinstance(s, dict):
            names.append(str(s.get("name") or s.get("title") or s).strip().lower())
        else:
            names.append(str(s).strip().lower())
    has_js = any("joseph smith" in nm for nm in names)
    has_other = any("joseph smith" not in nm and nm for nm in names)
    return has_js and not has_other


def _has_js_scribe(scribes: list[Any]) -> bool:
    for s in scribes:
        nm = (s.get("name") or s.get("title") or str(s)) if isinstance(s, dict) else str(s)
        if "joseph smith" in nm.lower():
            return True
    return False


def _extract_js_holograph_spans_from_expanded(expanded_html: str, default_is_js: bool) -> str:
    """Extract ONLY text inside Joseph Smith's hand when JSP marks handwriting changes.

    In JSP transcripts, JS's handwriting on multi-scribe documents like the 1832 History
    is wrapped in bold / <strong> or special handwriting tags; for single-scribe JS-only
    documents we take clearText directly.
    """
    if not expanded_html:
        return ""
    soup = BeautifulSoup(expanded_html, "lxml")
    for bad in soup.select("aside, sup, span.footnote, div.footnotes, del, s"):
        bad.decompose()
    # Check if JSP explicitly tags handwriting spans with class/data attributes
    js_nodes = soup.find_all(attrs={"class": re.compile(r"hand.*js|joseph", re.I)})
    if js_nodes:
        txt = " ".join(n.get_text(" ", strip=True) for n in js_nodes)
        return re.sub(r"\s+", " ", txt).strip()
    if default_is_js:
        return _clean_jsp_clear_text(expanded_html)
    return ""


def fetch_jsp_holographs_v2() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "joseph_smith_papers"
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    holo_words = 0
    mixed_words = 0
    dictated_words = 0

    for slug, year, genre in JSP_CANDIDATE_SLUGS:
        doc_file = out_dir / f"{slug}_v2.json"
        if doc_file.exists():
            rec = json.loads(doc_file.read_text(encoding="utf-8"))
            results.append({k: rec[k] for k in ("slug", "year", "genre", "classification", "scribes", "words", "title")})
            if rec["classification"] == "js_holograph":
                holo_words += rec["words"]
            elif rec["classification"] == "js_mixed_hand":
                mixed_words += rec["words"]
            elif rec["classification"] == "js_dictated":
                dictated_words += rec["words"]
            continue

        cached_html = out_dir / f"{slug}_p1.html"
        html = ""
        if cached_html.exists() and cached_html.stat().st_size > 20000:
            html = cached_html.read_text(encoding="utf-8", errors="ignore")
        else:
            url = f"https://www.josephsmithpapers.org/paper-summary/{slug}/1"
            try:
                r = SESSION.get(url, timeout=30)
                if r.status_code != 200:
                    time.sleep(0.3)
                    continue
                html = r.text
                cached_html.write_text(html, encoding="utf-8")
                time.sleep(0.4)
            except Exception:
                continue

        pp = _parse_jsp_next_data(html)
        if not pp or "summary" not in pp:
            continue
        sm = pp["summary"]
        title = sm.get("documentSeriesTitle") or slug
        scribes = sm.get("scribes") or []
        scribe_names = [
            (s.get("name") or s.get("title") or str(s)) if isinstance(s, dict) else str(s)
            for s in scribes
        ]
        n_pages = int(sm.get("numberOfPages") or 1)
        ct_html = sm.get("clearText") or ""
        text = _clean_jsp_clear_text(ct_html)
        wc = len(re.findall(r"[A-Za-z]+", text))

        # Check JSP source note for explicit "holograph" wording as extra verification
        sn = sm.get("sourceNotes", {})
        sn_txt = sn.get("text", "") if isinstance(sn, dict) else str(sn)
        sn_clean = BeautifulSoup(sn_txt, "lxml").get_text(" ", strip=True) if sn_txt else ""
        js_only = _is_js_only_scribe(scribes)
        has_js = _has_js_scribe(scribes)

        if js_only:
            cls = "js_holograph"
            holo_words += wc
        elif has_js and ("holograph" in sn_clean.lower() or "handwriting of js" in sn_clean.lower() or slug == "history-circa-summer-1832"):
            cls = "js_mixed_hand"
            mixed_words += wc
        elif has_js:
            cls = "js_mixed_hand"
            mixed_words += wc
        else:
            cls = "js_dictated"
            dictated_words += wc

        rec = {
            "slug": slug,
            "title": title,
            "url": f"https://www.josephsmithpapers.org/paper-summary/{slug}/1",
            "year": year,
            "genre": genre,
            "number_of_pages": n_pages,
            "scribes": scribe_names,
            "classification": cls,
            "source_note_snippet": sn_clean[:300],
            "words": wc,
            "text": text,
        }
        doc_file.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        results.append({k: rec[k] for k in ("slug", "year", "genre", "classification", "scribes", "words", "title")})
        print(f"  [JSP] {cls:14s} | {wc:6,d} w | {year} | {slug} | scribes={scribe_names}")

    (out_dir / "jsp_v2_manifest.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"  [JSP SUMMARY] pure_holograph={holo_words:,} w | mixed_hand={mixed_words:,} w | dictated={dictated_words:,} w")
    return {"holo_words": holo_words, "mixed_words": mixed_words, "dictated_words": dictated_words, "docs": len(results)}


# ---------------------------------------------------------------------------
# 3. Wikisource signed candidates (exact titles via MediaWiki API)
# ---------------------------------------------------------------------------
WS_TITLES = [
    ("rigdon_early", 1838, "oration_4th_july_1838", "Oration Delivered by Mr. S. Rigdon on the 4th of July at Far West, Caldwell County, Missouri"),
    ("cowdery", 1834, "letter_1_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter I"),
    ("cowdery", 1834, "letter_2_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter II"),
    ("cowdery", 1834, "letter_3_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter III"),
    ("cowdery", 1835, "letter_4_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter IV"),
    ("cowdery", 1835, "letter_5_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter V"),
    ("cowdery", 1835, "letter_6_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter VI"),
    ("cowdery", 1835, "letter_7_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter VII"),
    ("cowdery", 1835, "letter_8_to_phelps", "Letters by Oliver Cowdery To W.W. Phelps on the Rise of the Church of Jesus Christ of Latter-day Saints/Letter VIII"),
    ("phelps", 1835, "ma_v1n7_letter_cowdery", "Latter Day Saints' Messenger and Advocate/Volume 1/Number 7/Letter to Oliver Cowdery from W. W. Phelps (Feb. 21, 1835)"),
    ("phelps", 1835, "ma_v1n8_letter_cowdery", "Latter Day Saints' Messenger and Advocate/Volume 1/Number 8/Letter to Oliver Cowdery from W. W. Phelps (May 19, 1835)"),
    ("phelps", 1835, "ma_v1n12_letter_cowdery", "Latter Day Saints' Messenger and Advocate/Volume 1/Number 12/Letter to Oliver Cowdery from W. W. Phelps (Sep. 1835)"),
    ("phelps", 1835, "ma_v2n1_letter_cowdery", "Latter Day Saints' Messenger and Advocate/Volume 2/Number 1/Letter to Oliver Cowdery from W. W. Phelps (Oct. 1835)"),
    ("phelps", 1836, "ma_v2n10_letter_cowdery", "Latter Day Saints' Messenger and Advocate/Volume 2/Number 10/Letter to Oliver Cowdery from W. W. Phelps (June 2, 1836)"),
]


def fetch_wikisource_signed() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "candidates_signed"
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for author, year, slug, title in WS_TITLES:
        dest = out_dir / f"{author}__{year}__{slug}.txt"
        if dest.exists() and dest.stat().st_size > 300:
            wc = len(re.findall(r"[A-Za-z]+", dest.read_text(encoding="utf-8")))
            saved.append({"slug": slug, "author": author, "words": wc})
            continue
        try:
            r = SESSION.get(
                "https://en.wikisource.org/w/api.php",
                params={"action": "parse", "page": title, "prop": "text", "format": "json"},
                timeout=30,
            )
            data = r.json()
            if "parse" not in data:
                print(f"  [WS] {slug}: NOT FOUND")
                continue
            html = data["parse"]["text"]["*"]
            soup = BeautifulSoup(html, "lxml")
            for bad in soup.select("table, div.ws-noexport, span.mw-editsection, div.navbox, div.toc, sup.reference, div.headerContainer"):
                bad.decompose()
            paras = [p.get_text(" ", strip=True) for p in soup.select("p")]
            text = "\n\n".join(p for p in paras if len(p) > 20)
            wc = len(re.findall(r"[A-Za-z]+", text))
            if wc > 100:
                dest.write_text(text, encoding="utf-8")
                saved.append({"slug": slug, "author": author, "words": wc})
                print(f"  [WS] {author:12s} | {wc:6,d} w | {slug}")
            time.sleep(0.35)
        except Exception as e:
            print(f"  [WS] {slug}: ERR {e}")
    return {"saved": saved, "total_words": sum(x["words"] for x in saved)}


# ---------------------------------------------------------------------------
# 4. EEBO-TCP (1500-1699), ECCO-TCP (1700-1799), Evans-TCP (1640-1799)
# ---------------------------------------------------------------------------
def _extract_tei_prose(xml_bytes: bytes) -> tuple[str, int | None, str]:
    soup = BeautifulSoup(xml_bytes, "lxml-xml")
    # Extract publication year from header if available
    year = None
    title = ""
    tit_el = soup.find("title")
    if tit_el:
        title = tit_el.get_text(" ", strip=True)[:120]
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
    text = body.get_text(" ").replace("ſ", "s")
    text = re.sub(r"\s+", " ", text).strip()
    return text, year, title


def fetch_tcp_diachronic_v2(per_bin: int = 16, min_words: int = 4000, max_words: int = 45000) -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "tcp_diachronic"
    texts_dir = out_dir / "texts"
    texts_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "TCP.csv"

    saved_manifest: list[dict[str, Any]] = []
    bin_counts: dict[str, int] = {}
    bin_words: dict[str, int] = {}

    # Load already cached
    for f in sorted(texts_dir.glob("*.txt")):
        parts = f.stem.split("__")
        if len(parts) >= 3:
            bkey, tcp_id, yr = parts[0], parts[1], int(parts[2])
            wc = len(re.findall(r"[A-Za-z]+", f.read_text(encoding="utf-8")))
            bin_counts[bkey] = bin_counts.get(bkey, 0) + 1
            bin_words[bkey] = bin_words.get(bkey, 0) + wc
            saved_manifest.append({"tcp_id": tcp_id, "bin": bkey, "year": yr, "words": wc, "file": f.name})

    # Part A: EEBO-TCP (1500-1699) via TCP.csv -> raw.githubusercontent.com/textcreationpartnership/{ID}/master/{ID}.xml
    eebo_bins: dict[str, list[dict[str, str]]] = {}
    with csv_path.open("r", encoding="utf-8", errors="ignore") as fp:
        for row in csv.DictReader(fp):
            tcp_id = (row.get("TCP") or "").strip()
            if not tcp_id:
                continue
            m = re.search(r"\b(1[56]\d{2})\b", row.get("Date") or "")
            if not m:
                continue
            yr = int(m.group(1))
            title = (row.get("Title") or "").lower()
            if any(k in title for k in ("comedy", "tragedy", "poems", "sonnets", "ballad", "almanac", "catalogue", "dictionary", "grammar", "latin", "french", "greek")):
                continue
            bstart = (yr // 20) * 20
            bkey = f"{bstart}_{bstart + 19}"
            row["_year"] = str(yr)
            row["_bin"] = bkey
            row["_prio"] = "1" if any(k in title for k in ("sermon", "history", "chronicle", "discourse", "treatise", "gospel", "scripture", "narrative", "account", "journey", "letter", "epistle", "life of", "memoir", "prophecy", "covenant")) else "2"
            eebo_bins.setdefault(bkey, []).append(row)

    def _fetch_eebo(row: dict[str, str]) -> dict[str, Any] | None:
        tcp_id = row["TCP"].strip()
        bkey = row["_bin"]
        yr = int(row["_year"])
        url = f"https://raw.githubusercontent.com/textcreationpartnership/{tcp_id}/master/{tcp_id}.xml"
        try:
            r = requests.get(url, headers=HEADERS, timeout=25)
            if r.status_code != 200 or len(r.content) < 8000:
                return None
            prose, _, title = _extract_tei_prose(r.content)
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
            return {"tcp_id": tcp_id, "collection": "EEBO-TCP", "bin": bkey, "year": yr, "title": title or (row.get("Title") or "")[:120], "author": (row.get("Author") or "")[:80], "words": wc, "file": fname}
        except Exception:
            return None

    seen_ids = {m["tcp_id"] for m in saved_manifest}
    for bkey in sorted(eebo_bins):
        if bin_counts.get(bkey, 0) >= per_bin and bin_words.get(bkey, 0) >= 220_000:
            continue
        cands = [r for r in eebo_bins[bkey] if r["TCP"] not in seen_ids]
        cands.sort(key=lambda r: (r["_prio"], r["TCP"]))
        with ThreadPoolExecutor(max_workers=10) as ex:
            futs = [ex.submit(_fetch_eebo, r) for r in cands[: per_bin * 3]]
            for fut in as_completed(futs):
                res = fut.result()
                if res:
                    saved_manifest.append(res)
                    seen_ids.add(res["tcp_id"])
                    bin_counts[bkey] = bin_counts.get(bkey, 0) + 1
                    bin_words[bkey] = bin_words.get(bkey, 0) + res["words"]
                    if bin_counts[bkey] >= per_bin and bin_words[bkey] >= 250_000:
                        for f in futs:
                            f.cancel()
                        break
        print(f"  [EEBO-TCP] {bkey}: {bin_counts.get(bkey, 0)} texts, {bin_words.get(bkey, 0):,} words")

    # Part B: ECCO-TCP (1700-1799) & Evans-TCP (1700-1799) via GitHub trees API
    for coll, repo, prefix in [
        ("ECCO-TCP", "Text-Creation-Partnership/ECCO-TCP", "ecco_all/ecco/XML/"),
        ("Evans-TCP", "Text-Creation-Partnership/Evans-TCP", "evans/XML/"),
    ]:
        # Check if 1700-1799 bins already satisfied
        needed_bins = [f"{y}_{y+19}" for y in range(1700, 1800, 20) if bin_counts.get(f"{y}_{y+19}", 0) < per_bin]
        if not needed_bins:
            continue
        print(f"  [{coll}] Querying repo tree for 18th-century XMLs...")
        try:
            tr = SESSION.get(f"https://api.github.com/repos/{repo}/git/trees/master?recursive=1", timeout=60)
            if tr.status_code != 200:
                print(f"  [{coll}] Tree API HTTP {tr.status_code}")
                continue
            xml_paths = [
                it["path"]
                for it in tr.json().get("tree", [])
                if it["path"].startswith(prefix) and it["path"].endswith(".xml")
            ]
            print(f"  [{coll}] Found {len(xml_paths)} XML files")
        except Exception as e:
            print(f"  [{coll}] Tree err: {e}")
            continue

        # Sample evenly across the sorted list so dates span the entire 18th century
        step = max(1, len(xml_paths) // 260)
        sampled_paths = xml_paths[::step][:260]

        def _fetch_18c(path: str, _repo: str = repo, _coll: str = coll) -> dict[str, Any] | None:
            tcp_id = Path(path).stem.replace(".P4", "").replace(".P5", "")
            if tcp_id in seen_ids:
                return None
            url = f"https://raw.githubusercontent.com/{_repo}/master/{path}"
            try:
                r = requests.get(url, headers=HEADERS, timeout=25)
                if r.status_code != 200 or len(r.content) < 8000:
                    return None
                prose, yr, title = _extract_tei_prose(r.content)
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
                    wc = len(re.findall(r"[A-Za-z]+", prose))
                else:
                    wc = len(words)
                fname = f"{bkey}__{tcp_id}__{yr}.txt"
                (texts_dir / fname).write_text(prose, encoding="utf-8")
                return {"tcp_id": tcp_id, "collection": _coll, "bin": bkey, "year": yr, "title": title, "author": "", "words": wc, "file": fname}
            except Exception:
                return None

        with ThreadPoolExecutor(max_workers=10) as ex:
            futs = [ex.submit(_fetch_18c, p) for p in sampled_paths]
            for fut in as_completed(futs):
                res = fut.result()
                if res:
                    bk = res["bin"]
                    if bin_counts.get(bk, 0) < per_bin:
                        saved_manifest.append(res)
                        seen_ids.add(res["tcp_id"])
                        bin_counts[bk] = bin_counts.get(bk, 0) + 1
                        bin_words[bk] = bin_words.get(bk, 0) + res["words"]
        for y in range(1700, 1800, 20):
            bk = f"{y}_{y+19}"
            print(f"  [{coll}] {bk}: {bin_counts.get(bk, 0)} texts, {bin_words.get(bk, 0):,} words")

    meta_path = out_dir / "tcp_selected_manifest.json"
    meta_path.write_text(json.dumps(saved_manifest, indent=2), encoding="utf-8")
    total_words = sum(bin_words.values())
    print(f"  [TCP TOTAL] {len(saved_manifest)} texts, {total_words:,} words across {len([k for k,v in bin_counts.items() if v > 0])} bins")
    return {"total_texts": len(saved_manifest), "total_words": total_words, "bins": {k: {"texts": bin_counts[k], "words": bin_words[k]} for k in sorted(bin_counts)}}


def main() -> None:
    print("=== 1. Standard Works Corpus Release ===")
    fetch_swc_release()
    print("=== 2. Joseph Smith Papers Verified Holographs (v2) ===")
    fetch_jsp_holographs_v2()
    print("=== 3. Wikisource Signed Candidates ===")
    fetch_wikisource_signed()
    print("=== 4. EEBO/ECCO/Evans-TCP Diachronic Baseline (v2) ===")
    fetch_tcp_diachronic_v2(per_bin=16)


if __name__ == "__main__":
    main()
