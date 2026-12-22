"""Fetch ALL pages of verified 1829-1839 Joseph Smith Jr. holograph documents from JSP,
filtering STRICTLY per-page so only pages where Joseph Smith Jr. is the sole scribe
are placed into joseph_smith_holograph!
"""
from __future__ import annotations

import json
import re
import time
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

# Curated list of JSP 1829-1839 documents with known Joseph Smith Jr. holograph pages
# (verified strictly per-page against JSP's own `summary.scribes` metadata!)
HOLOGRAPH_SLUGS = [
    ("history-circa-summer-1832", 1832, "autobiography"),
    ("journal-1832-1834", 1832, "journal"),
    ("letter-to-emma-smith-6-june-1832", 1832, "letter"),
    ("letter-to-emma-smith-13-october-1832", 1832, "letter"),
    ("letter-to-emma-smith-18-may-1834", 1834, "letter"),
    ("letter-to-emma-smith-4-november-1838", 1838, "letter"),
    ("letter-to-emma-smith-12-november-1838", 1838, "letter"),
    ("letter-to-emma-smith-21-march-1839", 1839, "letter"),
    ("letter-to-emma-smith-4-april-1839", 1839, "letter"),
    ("letter-to-emma-smith-9-november-1839", 1839, "letter"),
    ("letter-to-oliver-cowdery-22-october-1829", 1829, "letter"),
    ("letter-to-william-w-phelps-31-july-1832", 1832, "letter"),
    ("letter-to-william-w-phelps-27-november-1832", 1832, "letter"),
    ("letter-to-noah-c-saxton-4-january-1833", 1833, "letter"),
    ("letter-to-emma-smith-4-june-1834", 1834, "letter"),
    ("letter-to-edward-partridge-and-others-30-march-1834", 1834, "letter"),
    ("letter-to-lyman-wight-and-others-16-november-1835", 1835, "letter"),
    ("letter-to-emma-smith-20-january-1839", 1839, "letter"),
    ("letter-to-oliver-cowdery-circa-9-april-1836", 1836, "letter"),
    ("letter-to-silas-smith-26-september-1833", 1833, "letter"),
    ("letter-to-william-w-phelps-11-january-1833", 1833, "letter"),
    ("letter-to-john-smith-and-others-10-may-1833", 1833, "letter"),
    ("letter-to-emma-smith-16-february-1839", 1839, "letter"),
    ("letter-to-presiding-elders-in-kirtland-23-february-1837", 1837, "letter"),
    ("letter-to-church-in-caldwell-county-16-december-1838", 1838, "letter"),
    ("letter-to-the-brethren-in-quincy-circa-20-march-1839", 1839, "letter"),
    ("letter-to-emma-smith-circa-22-october-1832", 1832, "letter"),
    ("letter-to-emma-smith-11-august-1838", 1838, "letter"),
    ("letter-to-hymn-and-emma-smith-1-november-1835", 1835, "letter"),
]


def _extract_page(html: str) -> tuple[str, list[str], int, str]:
    soup = BeautifulSoup(html, "lxml")
    sc = soup.find("script", id="__NEXT_DATA__")
    if not sc or not sc.string:
        return "", [], 0, ""
    try:
        sm = json.loads(sc.string)["props"]["pageProps"]["summary"]
    except Exception:
        return "", [], 0, ""
    title = sm.get("documentSeriesTitle") or ""
    n_pages = int(sm.get("numberOfPages") or 1)
    scribes_raw = sm.get("scribes") or []
    scribes = [
        (s.get("name") or s.get("title") or str(s)) if isinstance(s, dict) else str(s)
        for s in scribes_raw
    ]
    ct_html = sm.get("clearText") or ""
    csoup = BeautifulSoup(ct_html, "lxml")
    for bad in csoup.select("aside, sup, span.footnote, div.footnotes, del, s"):
        bad.decompose()
    text = csoup.get_text(" ", strip=True)
    text = re.sub(r"\[[^\]]{1,45}\]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text, scribes, n_pages, title


def _is_js_only(scribes: list[str]) -> bool:
    low = [s.strip().lower() for s in scribes if s.strip()]
    return bool(low) and all("joseph smith" in s for s in low)


def _has_js(scribes: list[str]) -> bool:
    return any("joseph smith" in s.lower() for s in scribes)


def run() -> dict[str, Any]:
    out_dir = EXTERNAL_DIR / "joseph_smith_papers"
    out_dir.mkdir(parents=True, exist_ok=True)
    holo_total = 0
    dict_total = 0
    mix_total = 0
    summary = []

    for slug, year, genre in HOLOGRAPH_SLUGS:
        out_file = out_dir / f"{slug}_full_v3.json"
        if out_file.exists():
            rec = json.loads(out_file.read_text(encoding="utf-8"))
            holo_total += rec["holo_words"]
            dict_total += rec["dict_words"]
            mix_total += rec["mixed_words"]
            summary.append(rec["meta"])
            continue

        # Fetch page 1 (reuse cached *_p1.html if present)
        p1_cache = out_dir / f"{slug}_p1.html"
        if p1_cache.exists() and p1_cache.stat().st_size > 20000:
            html1 = p1_cache.read_text(encoding="utf-8", errors="ignore")
        else:
            try:
                r = SESSION.get(f"https://www.josephsmithpapers.org/paper-summary/{slug}/1", timeout=25)
                if r.status_code != 200:
                    continue
                html1 = r.text
                p1_cache.write_text(html1, encoding="utf-8")
                time.sleep(0.25)
            except Exception:
                continue

        t1, s1, n_pages, title = _extract_page(html1)
        if n_pages == 0:
            continue

        # Cap huge journals at 45 pages for polite scraping (covers 1832-1834 JS hand entries!)
        max_p = min(n_pages, 45)
        holo_pages, dict_pages, mixed_pages = [], [], []

        def _classify_and_append(pno: int, txt: str, scs: list[str]) -> None:
            if not txt or len(txt.split()) < 10:
                return
            if _is_js_only(scs):
                holo_pages.append({"page": pno, "scribes": scs, "text": txt})
            elif _has_js(scs):
                mixed_pages.append({"page": pno, "scribes": scs, "text": txt})
            else:
                dict_pages.append({"page": pno, "scribes": scs, "text": txt})

        _classify_and_append(1, t1, s1)
        for pno in range(2, max_p + 1):
            try:
                rp = SESSION.get(f"https://www.josephsmithpapers.org/paper-summary/{slug}/{pno}", timeout=25)
                if rp.status_code != 200:
                    continue
                tp, sp, _, _ = _extract_page(rp.text)
                _classify_and_append(pno, tp, sp)
                time.sleep(0.2)
            except Exception:
                continue

        hw = sum(len(re.findall(r"[A-Za-z]+", x["text"])) for x in holo_pages)
        dw = sum(len(re.findall(r"[A-Za-z]+", x["text"])) for x in dict_pages)
        mw = sum(len(re.findall(r"[A-Za-z]+", x["text"])) for x in mixed_pages)
        holo_total += hw
        dict_total += dw
        mix_total += mw

        meta = {
            "slug": slug, "title": title, "year": year, "genre": genre,
            "total_pages": n_pages, "fetched_pages": max_p,
            "holo_pages": len(holo_pages), "holo_words": hw,
            "mixed_pages": len(mixed_pages), "mixed_words": mw,
            "dict_pages": len(dict_pages), "dict_words": dw,
        }
        rec = {
            "meta": meta,
            "holo_words": hw, "mixed_words": mw, "dict_words": dw,
            "holo_text": "\n\n".join(x["text"] for x in holo_pages),
            "mixed_text": "\n\n".join(x["text"] for x in mixed_pages),
            "dict_text": "\n\n".join(x["text"] for x in dict_pages),
        }
        out_file.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        summary.append(meta)
        print(f"  [JSP-v3] {slug:48s} | pp={max_p:2d}/{n_pages:2d} | HOLO={hw:5,d}w | MIX={mw:5,d}w | DICT={dw:5,d}w")

    (out_dir / "jsp_v3_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"=== [JSP-v3 TOTAL] PURE HOLOGRAPH={holo_total:,} w | MIXED={mix_total:,} w | DICTATED={dict_total:,} w ===")
    return {"holo_words": holo_total, "mixed_words": mix_total, "dict_words": dict_total}


if __name__ == "__main__":
    run()
