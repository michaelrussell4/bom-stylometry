"""Fetch additional strictly-signed Sidney Rigdon (1834-1844) & W. W. Phelps (1834-1836)
letters/articles from English Wikisource MediaWiki API (Rule #5: Periodical Bylines Only).

Saves clean paragraph prose to data/external/candidates_signed/ using the convention:
  <author_class>__<year>__<slug>.txt
Skips any page that duplicates an already-fetched document or lacks explicit attribution.
"""
from __future__ import annotations

import hashlib
import re
import time
from pathlib import Path
from typing import Any

import requests
from bs4 import BeautifulSoup

from bom_stylometry.constants import EXTERNAL_DIR

API_URL = "https://en.wikisource.org/w/api.php"
HEADERS = {"User-Agent": "bom-stylometry-research/0.2 (reproducible academic stylometry)"}
OUT_DIR = EXTERNAL_DIR / "candidates_signed"


def _list_prefix(prefix: str, limit: int = 500) -> list[str]:
    titles: list[str] = []
    params: dict[str, Any] = {
        "action": "query",
        "list": "allpages",
        "apprefix": prefix,
        "aplimit": min(limit, 500),
        "format": "json",
    }
    while True:
        r = requests.get(API_URL, params=params, headers=HEADERS, timeout=25)
        r.raise_for_status()
        data = r.json()
        for pg in data.get("query", {}).get("allpages", []):
            titles.append(pg["title"])
        if "continue" in data and len(titles) < limit:
            params.update(data["continue"])
            time.sleep(0.2)
        else:
            break
    return titles


def _fetch_page_html(title: str) -> str:
    params = {
        "action": "parse",
        "page": title,
        "prop": "text",
        "redirects": 1,
        "format": "json",
    }
    r = requests.get(API_URL, params=params, headers=HEADERS, timeout=25)
    r.raise_for_status()
    data = r.json()
    return data.get("parse", {}).get("text", {}).get("*", "")


def _clean_wikisource_html(html: str) -> tuple[str, str]:
    """Return (clean_prose, raw_text_for_byline_check)."""
    soup = BeautifulSoup(html, "lxml")
    # Remove navigation, headers, page numbers, edit links, footnotes, tables of metadata
    for sel in (
        ".ws-noexport", ".noprint", ".gen_header", ".header_notes",
        ".pagenum", ".mw-editsection", "table.headertemplate",
        "table.header_backlink", "div.header_notes", "sup.reference",
        "script", "style", ".references",
    ):
        for el in soup.select(sel):
            el.decompose()

    raw_text = soup.get_text("\n", strip=True)
    paras = []
    for p in soup.find_all("p"):
        t = p.get_text(" ", strip=True)
        # Skip tiny boilerplate or pure page markers
        if len(t.split()) < 6:
            continue
        t = re.sub(r"\s+", " ", t).strip()
        paras.append(t)
    clean_text = "\n\n".join(paras)
    return clean_text, raw_text


def _classify_title_and_byline(title: str, raw_text: str) -> tuple[str, int] | None:
    """Strictly match signed Rigdon (1834-1844) or Phelps (1834-1836) letters/articles."""
    low_t = title.lower()
    head = raw_text[:1200].lower()
    tail = raw_text[-1200:].lower()

    # Skip obvious 'to phelps' / 'to rigdon' correspondence (e.g., Cowdery's letters TO Phelps)
    # Only skip when there is NO 'from w. w. phelps' / 'from sidney rigdon'
    if ("to w. w. phelps" in low_t or "to w.w. phelps" in low_t) and not re.search(r"from\s+w\.?\s*w\.?\s*phelps", low_t):
        return None
    if ("to sidney rigdon" in low_t) and not re.search(r"from\s+(?:s\.|sidney)\s+rigdon", low_t):
        return None
    if "from the presidency" in low_t:
        return None
    if re.search(r"volume\s+\d+\s+number\s+\d+$", low_t) or low_t.endswith("/"):
        return None
    if any(x in low_t for x in ("to the saints", "dear brother")) and not (
        "rigdon" in low_t or "phelps" in low_t
    ):
        pass  # still check byline below

    # Check explicit year from title or text
    yr = None
    m_yr = re.search(r"\b(183[4-9]|184[0-4])\b", title + " " + raw_text[:400])
    if m_yr:
        yr = int(m_yr.group(1))

    # Rigdon (early: 1834-1844)
    is_rigdon_title = (
        ("from sidney rigdon" in low_t)
        or ("by sidney rigdon" in low_t)
        or ("sidney rigdon" in low_t and ("letter" in low_t or "address" in low_t or "oration" in low_t))
        or ("letter from s. rigdon" in low_t)
    )
    # Exclude letters *TO* Sidney Rigdon unless also *FROM* Rigdon
    if "to sidney rigdon" in low_t and "from sidney rigdon" not in low_t and "by sidney rigdon" not in low_t:
        is_rigdon_title = False
    has_rigdon_sig = bool(re.search(r"\b(?:s\.|sidney)\s+rigdon\b", tail[-400:]))

    if (is_rigdon_title or has_rigdon_sig) and ("to sidney rigdon" not in head[:250]):
        # Require explicit signature at end OR 'from/by sidney rigdon' in title
        if is_rigdon_title or has_rigdon_sig:
            # Make sure it's not primarily an Oliver Cowdery or Joseph Smith letter mentioning Rigdon
            if any(x in low_t for x in ("from oliver cowdery", "from w. w. phelps", "from joseph smith")):
                pass
            else:
                return ("rigdon_early", yr or 1836)

    # Phelps (1834-1836)
    is_phelps_title = (
        ("from w. w. phelps" in low_t)
        or ("by w. w. phelps" in low_t)
        or ("from w.w. phelps" in low_t)
        or ("w. w. phelps" in low_t and "letter" in low_t and "to w. w. phelps" not in low_t and "to w.w. phelps" not in low_t)
    )
    if "to w. w. phelps" in low_t or "to w.w. phelps" in low_t:
        if "from w. w. phelps" not in low_t and "from w.w. phelps" not in low_t:
            is_phelps_title = False
    has_phelps_sig = bool(re.search(r"\bw\.?\s*w\.?\s*phelps\b", tail[-350:]))

    if is_phelps_title or (has_phelps_sig and "from oliver cowdery" not in low_t and "from sidney rigdon" not in low_t):
        if yr is not None and yr > 1844:
            return None
        return ("phelps", yr or 1835)

    return None


def _text_fingerprint(text: str) -> str:
    norm = re.sub(r"[^a-z]+", "", text.lower())[:250]
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Build fingerprints & skip list of existing files
    existing_fps: set[str] = set()
    existing_names = {p.name.lower() for p in OUT_DIR.glob("*.txt")}
    for p in OUT_DIR.glob("*.txt"):
        existing_fps.add(_text_fingerprint(p.read_text(encoding="utf-8", errors="ignore")))

    prefixes = [
        "Latter Day Saints' Messenger and Advocate/",
        "Times and Seasons/",
        "The Evening and the Morning Star/",
    ]
    candidate_titles: list[str] = []
    for pref in prefixes:
        try:
            titles = _list_prefix(pref, limit=500)
            print(f"[API] {pref} -> {len(titles)} pages")
            for t in titles:
                lt = t.lower()
                # Pre-filter titles referencing Rigdon or Phelps (excluding 'to X' without 'from/by')
                if "rigdon" in lt or "phelps" in lt or "letter" in lt or "oration" in lt or "address" in lt:
                    # Prefer directly referencing rigdon/phelps to stay super focused & polite to API
                    if "rigdon" in lt or "phelps" in lt:
                        candidate_titles.append(t)
        except Exception as e:
            print(f"[WARN] Failed listing {pref}: {e}")

    print(f"[API] Total candidate title matches with Rigdon/Phelps: {len(candidate_titles)}")
    for t in candidate_titles:
        print(f"   - {t}")

    saved = 0
    skipped = 0
    for title in candidate_titles:
        low_t = title.lower()
        # Skip obvious 'to phelps' / 'to rigdon' correspondence (e.g., Cowdery's letters TO Phelps)
        if ("to w. w. phelps" in low_t or "to w.w. phelps" in low_t) and not re.search(r"from\s+w\.?\s*w\.?\s*phelps", low_t):
            skipped += 1
            continue
        if "to sidney rigdon" in low_t and not re.search(r"from\s+(?:s\.|sidney)\s+rigdon", low_t):
            skipped += 1
            continue
        if "from the presidency" in low_t:
            skipped += 1
            continue
        if "letter_i" in low_t and "cowdery" in low_t:
            skipped += 1
            continue

        try:
            html = _fetch_page_html(title)
            time.sleep(1.0)
        except Exception as e:
            if "429" in str(e):
                print(f"[RATE-LIMIT] backing off 6s for {title}")
                time.sleep(6.0)
                try:
                    html = _fetch_page_html(title)
                    time.sleep(1.5)
                except Exception as e2:
                    print(f"[WARN] Retry failed for {title}: {e2}")
                    continue
            else:
                print(f"[WARN] Fetch failed for {title}: {e}")
                continue

        clean, raw = _clean_wikisource_html(html)
        wc = len(re.findall(r"[A-Za-z]+", clean))
        if wc < 250:
            print(f"[SKIP] {title}: too short ({wc} words)")
            skipped += 1
            continue

        cls_info = _classify_title_and_byline(title, raw)
        if cls_info is None:
            print(f"[SKIP] {title}: failed strict signed-byline check")
            skipped += 1
            continue

        auth_cls, yr = cls_info
        # Extra safety: verify not duplicate of existing v1n12 EPUB or already-fetched files
        if "number 12" in low_t and "phelps" in low_t and "messenger and advocate" in low_t:
            print(f"[SKIP] {title}: overlaps local v1n12 Sep 1835 EPUB")
            skipped += 1
            continue
        fp = _text_fingerprint(clean)
        if fp in existing_fps:
            print(f"[SKIP] {title}: duplicate content fingerprint")
            skipped += 1
            continue

        # Also skip if it's obviously a short excerpt of existing July 4 1838 oration
        if "oration" in low_t and "1838" in low_t and "rigdon" in low_t:
            skipped += 1
            continue

        slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
        # Shorten common periodical prefixes
        slug = slug.replace("latter_day_saints_messenger_and_advocate_", "ma_")
        slug = slug.replace("times_and_seasons_", "ts_")
        slug = slug.replace("the_evening_and_the_morning_star_", "ems_")
        slug = slug.replace("volume_", "v").replace("_number_", "n")[:58].strip("_")
        out_name = f"{auth_cls}__{yr}__{slug}.txt"
        if out_name.lower() in existing_names:
            skipped += 1
            continue

        # Verify Rigdon/Phelps appears in last 600 chars OR title explicitly says 'from/by'
        from_or_by = ("from " in low_t) or ("by " in low_t) or ("oration" in low_t)
        if not from_or_by:
            print(f"[SKIP] {title}: no explicit 'from/by' byline in title")
            skipped += 1
            continue

        # Check end of text signature isn't someone else
        tail_low = raw[-300:].lower()
        if "oliver cowdery" in tail_low and "rigdon" not in tail_low and "phelps" not in tail_low:
            print(f"[SKIP] {title}: signed by Oliver Cowdery at end")
            skipped += 1
            continue

        (OUT_DIR / out_name).write_text(clean, encoding="utf-8")
        existing_fps.add(fp)
        existing_names.add(out_name.lower())
        saved += 1
        print(f"[SAVED] {out_name} ({wc:,} words) <- {title}")

    print(f"=== Done: saved {saved} new signed docs, skipped {skipped} ===")


if __name__ == "__main__":
    main()
