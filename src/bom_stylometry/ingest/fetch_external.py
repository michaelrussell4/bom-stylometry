"""Idempotent external corpus fetcher for bom-stylometry.

Downloads and caches public corpora under data/external/:
1. Stanford Jockers et al. (2008) dataset (bom.xml, dataMatrix.txt)
2. mikaelweiss/standard-works-corpus (schema.sql, seed.sql) for BoM speaker tags
3. Joseph Smith Papers verified 1829-1839 holographs (strictly separated from dictated texts)
4. Signed 19th-century candidate texts (Cowdery Letters I-VIII, Rigdon 1838 Oration, Phelps)
5. Stratified EEBO-TCP, ECCO-TCP, Evans-TCP diachronic baseline (1500-1800, 20-year bins)
6. Project Gutenberg known-truth structural controls & 19th-century impostors
"""
from __future__ import annotations

import csv
import io
import json
import re
import time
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


def _download_file(url: str, dest: Path, timeout: int = 60, min_bytes: int = 100) -> bool:
    if dest.exists() and dest.stat().st_size >= min_bytes:
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(3):
        try:
            r = SESSION.get(url, timeout=timeout)
            if r.status_code == 200 and len(r.content) >= min_bytes:
                dest.write_bytes(r.content)
                return True
            if r.status_code in (404, 410):
                return False
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return False


# ---------------------------------------------------------------------------
# 1. Stanford Jockers et al. (2008) dataset
# ---------------------------------------------------------------------------
def fetch_jockers_2008() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "jockers_2008"
    out_dir.mkdir(parents=True, exist_ok=True)
    files = {
        "bom.xml": "https://stacks.stanford.edu/file/druid:rs276tc2764/bom.xml",
        "dataMatrix.txt": "https://stacks.stanford.edu/file/druid:rs276tc2764/dataMatrix.txt",
    }
    status = {}
    for fname, url in files.items():
        ok = _download_file(url, out_dir / fname, timeout=90, min_bytes=1000)
        status[fname] = {
            "ok": ok,
            "bytes": (out_dir / fname).stat().st_size if ok else 0,
        }
        print(f"  [Jockers] {fname}: {'OK' if ok else 'FAIL'} ({status[fname]['bytes']:,} bytes)")
    return status


# ---------------------------------------------------------------------------
# 2. Standard Works Corpus (verse-level speaker / narrator attribution)
# ---------------------------------------------------------------------------
def fetch_standard_works_corpus() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "standard_works_corpus"
    out_dir.mkdir(parents=True, exist_ok=True)
    files = {
        "schema.sql": "https://raw.githubusercontent.com/mikaelweiss/standard-works-corpus/main/db/schema.sql",
        "seed.sql": "https://raw.githubusercontent.com/mikaelweiss/standard-works-corpus/main/db/seed.sql",
    }
    status = {}
    for fname, url in files.items():
        ok = _download_file(url, out_dir / fname, timeout=120, min_bytes=500)
        status[fname] = {
            "ok": ok,
            "bytes": (out_dir / fname).stat().st_size if ok else 0,
        }
        print(f"  [SWC] {fname}: {'OK' if ok else 'FAIL'} ({status[fname]['bytes']:,} bytes)")
    return status


# ---------------------------------------------------------------------------
# 3. Joseph Smith Papers verified 1829-1839 holographs
# ---------------------------------------------------------------------------
JSP_HOLOGRAPH_SLUGS = [
    ("history-circa-summer-1832", 1832, "autobiography"),
    ("letter-to-oliver-cowdery-22-october-1829", 1829, "letter"),
    ("letter-to-emma-smith-6-june-1832", 1832, "letter"),
    ("letter-to-william-w-phelps-31-july-1832", 1832, "letter"),
    ("letter-to-emma-smith-13-october-1832", 1832, "letter"),
    ("letter-to-william-w-phelps-27-november-1832", 1832, "letter"),
    ("letter-to-noah-c-saxton-4-january-1833", 1833, "letter"),
    ("letter-to-william-w-phelps-11-january-1833", 1833, "letter"),
    ("letter-to-edward-partridge-and-others-30-march-1834", 1834, "letter"),
    ("letter-to-emma-smith-18-may-1834", 1834, "letter"),
    ("letter-to-emma-smith-4-june-1834", 1834, "letter"),
    ("letter-to-emma-smith-4-november-1838", 1838, "letter"),
    ("letter-to-emma-smith-12-november-1838", 1838, "letter"),
    ("letter-to-emma-smith-21-march-1839", 1839, "letter"),
    ("letter-to-emma-smith-4-april-1839", 1839, "letter"),
    ("letter-to-edward-partridge-and-others-22-march-1839", 1839, "letter"),
    ("letter-to-church-and-edward-partridge-20-march-1839", 1839, "letter"),
    ("letter-to-emma-smith-9-november-1839", 1839, "letter"),
    ("journal-1832-1834", 1832, "journal"),
    ("letter-to-john-smith-and-others-10-may-1833", 1833, "letter"),
    ("letter-to-kirtland-high-council-and-others-20-june-1834", 1834, "letter"),
    ("letter-to-oliver-cowdery-and-others-10-august-1835", 1835, "letter"),
    ("letter-to-william-w-phelps-18-june-1833", 1833, "letter"),
    ("letter-to-hymn-or-emma-smith-1-november-1835", 1835, "letter"),
]


def _extract_jsp_transcript(html: str) -> tuple[str, int, str]:
    """Extract main transcript text and page count from a JSP paper-summary page."""
    soup = BeautifulSoup(html, "lxml")

    # Try to read total page count
    total_pages = 1
    page_ind = soup.find(string=re.compile(r"of\s+(\d+)\s*$", re.I))
    if page_ind:
        m = re.search(r"of\s+(\d+)\s*$", page_ind.strip(), re.I)
        if m:
            total_pages = min(int(m.group(1)), 120)

    # Check source/handwriting metadata snippet
    meta_text = ""
    for kw in ("Handwriting", "handwriting", "holograph", "Holograph", "Scribe", "Source Note"):
        node = soup.find(string=re.compile(kw))
        if node and node.parent and node.parent.parent:
            meta_text += " " + node.parent.parent.get_text(" ", strip=True)[:300]

    # Transcript container on JSP
    selectors = [
        "div.transcript-text",
        "div.document-transcript",
        "section.transcript",
        "div#transcript",
        "div.doc-text",
        "article",
    ]
    container = None
    for sel in selectors:
        found = soup.select_one(sel)
        if found and len(found.get_text(" ", strip=True)) > 120:
            container = found
            break

    if container is None:
        # Fallback: inspect __NEXT_DATA__ or largest content div
        next_data = soup.find("script", id="__NEXT_DATA__")
        if next_data and next_data.string:
            return f"__NEXT_DATA__:{len(next_data.string)}", total_pages, meta_text.strip()
        # Try any script containing transcript HTML
        for sc in soup.find_all("script"):
            if sc.string and "transcript" in sc.string.lower() and len(sc.string) > 500:
                return f"__SCRIPT_TRANSCRIPT__:{len(sc.string)}", total_pages, meta_text.strip()
        return "", total_pages, meta_text.strip()

    # Remove editorial footnote markers, strikethroughs, and superscripts
    for bad in container.select("sup, span.footnote, div.footnotes, del, s, span.strikethrough, span.editorial-note"):
        bad.decompose()
    text = container.get_text("\n", strip=True)
    # Remove bracketed editorial insertions like [p. 1] or [editorial note]
    text = re.sub(r"\[(?:p\.|fig\.|blank|illeg\.|cut|torn|seal|editorial)[^\]]*\]", " ", text, flags=re.I)
    return text, total_pages, meta_text.strip()


def fetch_jsp_holographs() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "joseph_smith_papers"
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = out_dir / "jsp_manifest.json"

    results = []
    for slug, year, genre in JSP_HOLOGRAPH_SLUGS:
        doc_path = out_dir / f"{slug}.json"
        if doc_path.exists():
            rec = json.loads(doc_path.read_text(encoding="utf-8"))
            results.append({k: rec[k] for k in ("slug", "year", "genre", "pages", "words", "status", "meta_hint") if k in rec})
            continue

        url = f"https://www.josephsmithpapers.org/paper-summary/{slug}/1"
        try:
            r = SESSION.get(url, timeout=30)
            if r.status_code != 200:
                results.append({"slug": slug, "year": year, "status": f"HTTP_{r.status_code}", "words": 0})
                time.sleep(0.4)
                continue
            raw_html_path = out_dir / f"{slug}_p1.html"
            if "__NEXT_DATA__" in r.text[:200000] or len(r.text) > 5000:
                raw_html_path.write_text(r.text, encoding="utf-8")

            p1_text, total_pages, meta_hint = _extract_jsp_transcript(r.text)
            if p1_text.startswith("__"):
                # Save HTML for parser inspection
                results.append({"slug": slug, "year": year, "status": p1_text, "pages": total_pages, "words": 0, "meta_hint": meta_hint[:200]})
                time.sleep(0.4)
                continue

            pages_text = [p1_text] if p1_text else []
            for pno in range(2, min(total_pages + 1, 80)):
                time.sleep(0.45)
                rp = SESSION.get(f"https://www.josephsmithpapers.org/paper-summary/{slug}/{pno}", timeout=30)
                if rp.status_code == 200:
                    pt, _, _ = _extract_jsp_transcript(rp.text)
                    if pt and not pt.startswith("__"):
                        pages_text.append(pt)
                else:
                    break

            full_text = "\n\n".join(pages_text)
            wc = len(re.findall(r"[A-Za-z]+", full_text))
            rec = {
                "slug": slug,
                "url": url,
                "year": year,
                "genre": genre,
                "pages": len(pages_text),
                "words": wc,
                "status": "OK" if wc > 0 else "EMPTY",
                "meta_hint": meta_hint[:400],
                "text": full_text,
            }
            doc_path.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
            results.append({k: rec[k] for k in ("slug", "year", "genre", "pages", "words", "status", "meta_hint")})
            print(f"  [JSP] {slug}: {rec['status']} ({wc:,} words, {len(pages_text)} pp)")
            time.sleep(0.45)
        except Exception as e:
            results.append({"slug": slug, "year": year, "status": f"ERR:{e}", "words": 0})
            print(f"  [JSP] {slug}: ERR {e}")

    manifest_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    total_words = sum(r.get("words", 0) for r in results)
    print(f"  [JSP] Total harvested words across {len(results)} slugs: {total_words:,}")
    return {"slugs": len(results), "total_words": total_words, "details": results}


# ---------------------------------------------------------------------------
# 4. Signed 19th-century candidates (Wikisource clean texts)
# ---------------------------------------------------------------------------
WIKISOURCE_CANDIDATES = [
    ("rigdon_early", 1838, "oration_4th_july_1838", "https://en.wikisource.org/wiki/Oration_Delivered_by_Mr._S._Rigdon_on_the_4th_of_July,_1838"),
    ("cowdery", 1834, "letter_1_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_I"),
    ("cowdery", 1834, "letter_2_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_II"),
    ("cowdery", 1834, "letter_3_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_III"),
    ("cowdery", 1835, "letter_4_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_IV"),
    ("cowdery", 1835, "letter_5_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_V"),
    ("cowdery", 1835, "letter_6_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_VI"),
    ("cowdery", 1835, "letter_7_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_VII"),
    ("cowdery", 1835, "letter_8_to_phelps", "https://en.wikisource.org/wiki/Letters_by_Oliver_Cowdery_to_W._W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints/Letter_VIII"),
]


def fetch_signed_candidates() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "candidates_signed"
    out_dir.mkdir(parents=True, exist_ok=True)
    status = []
    for author, year, slug, url in WIKISOURCE_CANDIDATES:
        dest = out_dir / f"{author}__{year}__{slug}.txt"
        if dest.exists() and dest.stat().st_size > 200:
            wc = len(re.findall(r"[A-Za-z]+", dest.read_text(encoding="utf-8")))
            status.append({"slug": slug, "ok": True, "words": wc})
            continue
        try:
            r = SESSION.get(url, timeout=30)
            if r.status_code != 200:
                status.append({"slug": slug, "ok": False, "code": r.status_code})
                print(f"  [WS] {slug}: HTTP {r.status_code}")
                continue
            soup = BeautifulSoup(r.text, "lxml")
            body = soup.select_one("div.mw-parser-output")
            if not body:
                status.append({"slug": slug, "ok": False, "code": "NO_BODY"})
                continue
            for junk in body.select("table, div.ws-noexport, span.mw-editsection, div.navbox, div.toc, sup.reference"):
                junk.decompose()
            paras = [p.get_text(" ", strip=True) for p in body.select("p")]
            text = "\n\n".join(p for p in paras if len(p) > 20)
            if len(text) > 200:
                dest.write_text(text, encoding="utf-8")
                wc = len(re.findall(r"[A-Za-z]+", text))
                status.append({"slug": slug, "ok": True, "words": wc})
                print(f"  [WS] {slug}: OK ({wc:,} words)")
            else:
                status.append({"slug": slug, "ok": False, "code": "SHORT"})
            time.sleep(0.4)
        except Exception as e:
            status.append({"slug": slug, "ok": False, "err": str(e)})
    return {"items": status}


# ---------------------------------------------------------------------------
# 5. Project Gutenberg known-truth structural controls & 19th-c impostors
# ---------------------------------------------------------------------------
GUTENBERG_BOOKS = [
    ("control_federalist", "publius", 1788, "federalist_papers", 1404, "essays"),
    ("control_bleak_house", "dickens", 1853, "bleak_house", 1023, "novel"),
    ("control_twain_pastiche", "twain", 1881, "prince_and_the_pauper", 1837, "novel_archaic"),
    ("control_twain_modern", "twain", 1876, "tom_sawyer", 74, "novel"),
    ("control_twain_modern", "twain", 1869, "innocents_abroad", 3176, "travel"),
    ("impostor", "cooper", 1826, "last_of_the_mohicans", 940, "novel"),
    ("impostor", "cooper", 1823, "the_pioneers", 2275, "novel"),
    ("impostor", "irving", 1819, "sketch_book", 2048, "essays"),
    ("impostor", "irving", 1809, "history_of_new_york", 13042, "satire"),
    ("impostor", "hawthorne", 1850, "scarlet_letter", 25344, "novel"),
    ("impostor", "hawthorne", 1837, "twice_told_tales", 13707, "stories"),
    ("impostor", "melville", 1851, "moby_dick", 2701, "novel"),
    ("impostor", "emerson", 1841, "essays_first_series", 2944, "essays"),
    ("impostor", "longfellow", 1839, "hyperion", 4741, "novel"),
    ("impostor", "longfellow", 1849, "kavanagh", 8391, "novel"),
    ("impostor", "dickens", 1850, "david_copperfield", 766, "novel"),
]


def _strip_gutenberg_boilerplate(text: str) -> str:
    start_m = re.search(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK[^\n]*\*\*\*", text, re.I)
    end_m = re.search(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK[^\n]*\*\*\*", text, re.I)
    if start_m:
        text = text[start_m.end():]
    if end_m:
        text = text[:end_m.start()]
    return text.strip()


def fetch_gutenberg_controls() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "gutenberg_controls"
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for group, author, year, slug, pg_id, genre in GUTENBERG_BOOKS:
        dest = out_dir / f"{group}__{author}__{year}__{slug}.txt"
        if dest.exists() and dest.stat().st_size > 10000:
            wc = len(re.findall(r"[A-Za-z]+", dest.read_text(encoding="utf-8")))
            results.append({"slug": slug, "pg_id": pg_id, "ok": True, "words": wc})
            continue
        urls = [
            f"https://www.gutenberg.org/cache/epub/{pg_id}/pg{pg_id}.txt",
            f"https://www.gutenberg.org/files/{pg_id}/{pg_id}-0.txt",
            f"https://www.gutenberg.org/files/{pg_id}/{pg_id}.txt",
        ]
        ok = False
        for u in urls:
            try:
                r = SESSION.get(u, timeout=45)
                if r.status_code == 200 and len(r.text) > 10000:
                    cleaned = _strip_gutenberg_boilerplate(r.text)
                    dest.write_text(cleaned, encoding="utf-8")
                    wc = len(re.findall(r"[A-Za-z]+", cleaned))
                    results.append({"slug": slug, "pg_id": pg_id, "ok": True, "words": wc})
                    print(f"  [PG] #{pg_id} {slug}: OK ({wc:,} words)")
                    ok = True
                    break
            except Exception:
                continue
        if not ok:
            results.append({"slug": slug, "pg_id": pg_id, "ok": False, "words": 0})
            print(f"  [PG] #{pg_id} {slug}: FAIL")
        time.sleep(0.3)
    return {"books": results}


# ---------------------------------------------------------------------------
# 6. Stratified EEBO-TCP, ECCO-TCP, Evans-TCP diachronic baseline (1500-1800)
# ---------------------------------------------------------------------------
def _extract_tei_body_prose(xml_bytes: bytes) -> str:
    soup = BeautifulSoup(xml_bytes, "lxml-xml")
    body = soup.find("body")
    if body is None:
        return ""
    for bad in body.find_all(["note", "foreign", "bibl", "fw", "figure", "gap", "table"]):
        bad.decompose()
    text = body.get_text(" ")
    text = text.replace("ſ", "s")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def fetch_tcp_diachronic(per_bin: int = 16, min_words: int = 4000, max_words: int = 60000) -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "tcp_diachronic"
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "TCP.csv"
    if not _download_file(
        "https://raw.githubusercontent.com/textcreationpartnership/Texts/master/TCP.csv",
        csv_path,
        timeout=90,
        min_bytes=100000,
    ):
        raise RuntimeError("Failed to download TCP.csv index from GitHub")

    # Parse TCP.csv and bucket by 20-year bin (1500-1800)
    bins: dict[str, list[dict[str, str]]] = {}
    with csv_path.open("r", encoding="utf-8", errors="ignore") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            tcp_id = (row.get("TCP") or "").strip()
            lang = (row.get("Language") or row.get("Lang") or "").lower()
            if not tcp_id or (lang and "eng" not in lang):
                continue
            date_str = row.get("Date") or ""
            m = re.search(r"\b(1[567]\d{2})\b", date_str)
            if not m:
                continue
            yr = int(m.group(1))
            if yr < 1500 or yr > 1800:
                continue
            # Exclude verse/plays when detectable from title keywords to favor prose
            title = (row.get("Title") or "").lower()
            if any(k in title for k in ("comedy", "tragedy", "poems", "sonnets", "ballad", "almanac", "catalogue", "dictionary", "grammar")):
                continue
            bstart = (yr // 20) * 20
            if bstart == 1800:
                bstart = 1780
            bkey = f"{bstart}_{bstart + 19}"
            row["_year"] = str(yr)
            row["_bin"] = bkey
            # Prioritize religious/historical/narrative prose
            row["_prio"] = "1" if any(k in title for k in ("sermon", "history", "chronicle", "discourse", "treatise", "gospel", "bible", "scripture", "narrative", "account", "journey", "letter", "epistle", "life of", "memoir", "prophecy", "covenant")) else "2"
            bins.setdefault(bkey, []).append(row)

    # Sort deterministically within each bin (priority prose first, balanced across EEBO/ECCO/Evans prefixes A/B/K/N)
    selected: list[dict[str, str]] = []
    for bkey in sorted(bins):
        candidates = bins[bkey]
        candidates.sort(key=lambda r: (r["_prio"], r["TCP"]))
        # Take up to per_bin * 2 candidates to account for short/missing/non-prose XMLs
        selected.extend(candidates[: per_bin * 2])

    meta_path = out_dir / "tcp_selected_manifest.json"
    texts_dir = out_dir / "texts"
    texts_dir.mkdir(parents=True, exist_ok=True)

    # Download & extract concurrently
    bin_counts: dict[str, int] = {}
    bin_words: dict[str, int] = {}
    saved_manifest: list[dict[str, Any]] = []

    # First check already cached files
    for bkey in sorted(bins):
        bin_counts[bkey] = 0
        bin_words[bkey] = 0
    for f in sorted(texts_dir.glob("*.txt")):
        parts = f.stem.split("__")
        if len(parts) >= 3:
            bkey = parts[0]
            tcp_id = parts[1]
            yr = int(parts[2])
            txt = f.read_text(encoding="utf-8")
            wc = len(txt.split())
            bin_counts[bkey] = bin_counts.get(bkey, 0) + 1
            bin_words[bkey] = bin_words.get(bkey, 0) + wc
            saved_manifest.append({"tcp_id": tcp_id, "bin": bkey, "year": yr, "words": wc, "file": f.name})

    to_fetch = []
    seen_ids = {m["tcp_id"] for m in saved_manifest}
    for row in selected:
        bkey = row["_bin"]
        if bin_counts.get(bkey, 0) >= per_bin:
            continue
        if row["TCP"] in seen_ids:
            continue
        to_fetch.append(row)

    def _fetch_one(row: dict[str, str]) -> dict[str, Any] | None:
        tcp_id = row["TCP"].strip()
        bkey = row["_bin"]
        yr = int(row["_year"])
        urls = [
            f"https://raw.githubusercontent.com/textcreationpartnership/{tcp_id}/master/{tcp_id}.P4.xml",
            f"https://raw.githubusercontent.com/textcreationpartnership/{tcp_id}/master/{tcp_id}.P5.xml",
        ]
        for u in urls:
            try:
                r = requests.get(u, headers=HEADERS, timeout=25)
                if r.status_code == 200 and len(r.content) > 8000:
                    prose = _extract_tei_body_prose(r.content)
                    words = re.findall(r"[A-Za-z]+", prose)
                    if len(words) < min_words:
                        return None
                    # Truncate very large books at max_words so single books don't dominate a bin
                    if len(words) > max_words:
                        prose = " ".join(prose.split()[:max_words])
                        wc = len(re.findall(r"[A-Za-z]+", prose))
                    else:
                        wc = len(words)
                    fname = f"{bkey}__{tcp_id}__{yr}.txt"
                    (texts_dir / fname).write_text(prose, encoding="utf-8")
                    coll = "EEBO-TCP" if tcp_id[0] in ("A", "B") else ("ECCO-TCP" if tcp_id[0] == "K" else ("Evans-TCP" if tcp_id[0] == "N" else "TCP"))
                    return {
                        "tcp_id": tcp_id,
                        "collection": coll,
                        "bin": bkey,
                        "year": yr,
                        "title": (row.get("Title") or "")[:120],
                        "author": (row.get("Author") or "")[:80],
                        "words": wc,
                        "file": fname,
                    }
            except Exception:
                continue
        return None

    # Fetch bin by bin with modest parallelism to stop once each bin hits per_bin
    for bkey in sorted(bins):
        if bin_counts.get(bkey, 0) >= per_bin and bin_words.get(bkey, 0) >= 220_000:
            continue
        batch = [r for r in to_fetch if r["_bin"] == bkey]
        if not batch:
            continue
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = [ex.submit(_fetch_one, r) for r in batch[: per_bin * 2]]
            for fut in as_completed(futs):
                res = fut.result()
                if res is not None:
                    saved_manifest.append(res)
                    bin_counts[bkey] = bin_counts.get(bkey, 0) + 1
                    bin_words[bkey] = bin_words.get(bkey, 0) + res["words"]
                    if bin_counts[bkey] >= per_bin and bin_words[bkey] >= 250_000:
                        for f in futs:
                            f.cancel()
                        break
        print(f"  [TCP] Bin {bkey}: {bin_counts.get(bkey, 0)} texts, {bin_words.get(bkey, 0):,} words")

    meta_path.write_text(json.dumps(saved_manifest, indent=2), encoding="utf-8")
    return {
        "total_texts": len(saved_manifest),
        "total_words": sum(bin_words.values()),
        "bins": {k: {"texts": bin_counts[k], "words": bin_words[k]} for k in sorted(bin_counts)},
    }


def main() -> None:
    print("=== 1. Stanford Jockers (2008) ===")
    fetch_jockers_2008()
    print("=== 2. Standard Works Corpus ===")
    fetch_standard_works_corpus()
    print("=== 3. Joseph Smith Papers Holographs ===")
    fetch_jsp_holographs()
    print("=== 4. Signed Candidate Texts (Wikisource) ===")
    fetch_signed_candidates()
    print("=== 5. Project Gutenberg Controls & Impostors ===")
    fetch_gutenberg_controls()
    print("=== 6. EEBO/ECCO/Evans-TCP Diachronic Baseline ===")
    fetch_tcp_diachronic(per_bin=16)


if __name__ == "__main__":
    main()
