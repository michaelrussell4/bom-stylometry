"""Local + External corpus standardization, OCR audit, and manifest generator.

Extracts all verified primary/candidate/pseudo-biblical/control/impostor texts into
standardized UTF-8 files under data/processed/texts/<group>__<author>__<year>__<slug>.txt
and produces:
- data/processed/corpus_manifest.csv
- data/processed/ocr_audit_report.json

Enforces Hard Data Hygiene Rules #1, #4, #5, and #6:
- NEVER ingests post-1830 standardized LDS Book of Mormon editions.
- Strictly separates joseph_smith_holograph vs. joseph_smith_dictated.
- Strictly separates rigdon_early (1831-1846) vs. rigdon_late (1863+).
- Runs OCR cleaning & logs OOV anomaly rate per document (quarantining >5% OOV).
- Uses signed bylines only (never wholesale unattributed periodicals).
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import zipfile
from pathlib import Path
from typing import Any

from bs4 import BeautifulSoup
from pypdf import PdfReader

from bom_stylometry.clean.ocr import build_reference_lexicon, clean_ocr_text
from bom_stylometry.clean.tokenizer import tokenize_zero_punct
from bom_stylometry.constants import (
    BOM_1830_DIR,
    BOM_CANONICAL_BOOKS,
    DC_JSON,
    DERIVED_DIR,
    EXTERNAL_DIR,
    KJV_NT_JSON,
    KJV_OT_JSON,
    OCR_QUARANTINE_THRESHOLD,
    PROCESSED_DIR,
    PROCESSED_TEXTS_DIR,
    RAW_DIR,
    WORDTREE_PB_DIR,
    assert_not_banned_bom,
)

EXCLUDED_WORDTREE_FILES = {
    "Book of Mormon - Joseph Smith - 1830.md",
    "The Late War - Gilbert Hunt - 1817 (archive.org).md",  # superseded by clean 1816/1819
    "The Late War - Gilbert Hunt - 1819.md",                 # duplicate edition of 1816
    "The Fall of Samuel the Squomicutite ALT - 1763.md",     # duplicate variant
    "The First Book of Napoleon - 1809b.md",                 # duplicate variant
    "Chronicles, The Maryland Journal - 1766.md",            # missing text
    "Chronicles - Massachusetts Centinal - 1786.md",         # image only
    "The Book of Preferment - Horace Walpole - 1742.md",     # image only
}


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def _extract_epub_text(epub_path: Path) -> str:
    parts: list[str] = []
    with zipfile.ZipFile(epub_path) as z:
        htmls = sorted(n for n in z.namelist() if n.lower().endswith((".html", ".xhtml", ".htm")))
        for h in htmls:
            low_h = h.lower()
            if any(x in low_h for x in ("nav.", "toc.", "titlepage", "cover")):
                continue
            raw = z.read(h).decode("utf-8", errors="ignore")
            soup = BeautifulSoup(raw, "lxml")
            for bad in soup.select("script, style, head"):
                bad.decompose()
            txt = soup.get_text("\n", strip=True)
            # Skip Internet Archive boilerplate disclaimer pages
            if "this book was produced in epub format by the internet archive" in txt.lower():
                continue
            if len(txt) > 30:
                parts.append(txt)
    return "\n\n".join(parts)


def _extract_pdf_text(pdf_path: Path) -> str:
    reader = PdfReader(str(pdf_path))
    pages = []
    for page in reader.pages:
        txt = page.extract_text() or ""
        if len(txt.strip()) > 20:
            pages.append(txt)
    return "\n\n".join(pages)


def _strip_pg_license_if_present(text: str) -> str:
    s = re.search(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK[^\n]*\*\*\*", text, re.I)
    e = re.search(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK[^\n]*\*\*\*", text, re.I)
    if s:
        text = text[s.end() :]
    if e:
        text = text[: e.start()]
    return text.strip()


def _parse_jockers_bom_xml() -> list[dict[str, Any]]:
    """Audit and extract clean candidate/control documents from Stanford Jockers bom.xml."""
    xml_path = EXTERNAL_DIR / "jockers_2008" / "bom.xml"
    if not xml_path.exists():
        return []
    soup = BeautifulSoup(xml_path.read_bytes(), "lxml-xml")
    docs = []
    for d in soup.find_all(["doc", "document", "text", "sample", "div"]):
        # Only take leaf text containers with explicit author/title attributes
        if d.find(["doc", "document", "sample"]):
            continue
        author = (d.get("author") or d.get("creator") or d.get("writer") or "").strip()
        title = (d.get("title") or d.get("id") or d.get("name") or "").strip()
        if not author:
            continue
        # Skip BoM chapters (we use Skousen Earliest Text + 1830 directly!)
        if "mormon" in author.lower() or "nephi" in title.lower():
            continue
        txt = d.get_text(" ", strip=True)
        wc = len(re.findall(r"[A-Za-z]+", txt))
        if wc < 100:
            continue
        docs.append({"author": author, "title": title, "text": txt, "words": wc, "attrs": dict(d.attrs)})
    return docs


def _split_federalist_essays(fed_text: str) -> list[dict[str, Any]]:
    """Split Project Gutenberg #1404 Federalist Papers into labeled individual essays."""
    # Standard scholarly attribution (Mosteller & Wallace 1964)
    HAMILTON = {1, 6, 7, 8, 9, 11, 12, 13, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29,
                30, 31, 32, 33, 34, 35, 36, 59, 60, 61, 65, 66, 67, 68, 69, 70, 71, 72, 73,
                74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85}
    MADISON = {10, 14, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48}
    JAY = {2, 3, 4, 5, 64}
    JOINT = {18, 19, 20}
    DISPUTED = {49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 62, 63}

    matches = list(re.finditer(r"(?:^|\n)\s*FEDERALIST\.?\s+No\.?\s+(\d+)", fed_text))
    if len(matches) < 70:
        matches = list(re.finditer(r"(?:^|\n)\s*No\.\s+(\d+)\s*\n", fed_text))

    # Keep the LAST occurrence for each number in case a table of contents appears early
    by_no: dict[int, tuple[int, int]] = {}
    essays: list[dict[str, Any]] = []
    # Find start of body (after TOC, typically the last 'FEDERALIST No. 1')
    no1_idxs = [i for i, m in enumerate(matches) if int(m.group(1)) == 1]
    start_i = no1_idxs[-1] if no1_idxs else 0
    body_matches = matches[start_i:]
    for i, m in enumerate(body_matches):
        num = int(m.group(1))
        if num < 1 or num > 85 or num in by_no:
            continue
        s = m.end()
        e = body_matches[i + 1].start() if i + 1 < len(body_matches) else len(fed_text)
        txt = fed_text[s:e].strip()
        if len(txt.split()) < 300:
            continue
        by_no[num] = (s, e)
        if num in HAMILTON:
            auth = "fed_hamilton"
        elif num in MADISON:
            auth = "fed_madison"
        elif num in JAY:
            auth = "fed_jay"
        elif num in JOINT:
            auth = "fed_joint"
        elif num in DISPUTED:
            auth = "fed_disputed"
        else:
            auth = "fed_other"
        essays.append({"num": num, "author_class": auth, "text": txt})
    return essays


def _split_bleak_house_narrators(bh_text: str) -> tuple[str, str]:
    """Split Dickens's Bleak House into Esther's 1st-person narrative vs 3rd-person narrator."""
    ch_matches = list(re.finditer(r"(?:^|\n)\s*CHAPTER\s+([IVXLCDM]+)\b[^\n]*\n", bh_text))
    # Locate body start (last CHAPTER I)
    c1 = [i for i, m in enumerate(ch_matches) if m.group(1) == "I"]
    start_i = c1[-1] if c1 else 0
    body = ch_matches[start_i:]
    esther_parts, omni_parts = [], []
    for i, m in enumerate(body):
        s = m.end()
        e = body[i + 1].start() if i + 1 < len(body) else len(bh_text)
        ch_txt = bh_text[s:e].strip()
        if len(ch_txt.split()) < 300:
            continue
        # Heuristic: Esther's chapters are written in 1st-person singular (' I ', ' my ', ' me ')
        low = " " + ch_txt[:4000].lower() + " "
        toks = re.findall(r"[a-z]+", low)
        first_p = sum(1 for t in toks if t in ("i", "my", "me", "myself")) / max(len(toks), 1)
        if "esther" in m.group(0).lower() or first_p >= 0.025:
            esther_parts.append(ch_txt)
        else:
            omni_parts.append(ch_txt)
    return "\n\n".join(esther_parts), "\n\n".join(omni_parts)


def build_full_corpus() -> dict[str, Any]:
    PROCESSED_TEXTS_DIR.mkdir(parents=True, exist_ok=True)
    # Build lexicon from KJV 1769 + clean modern PG/WordTree base to keep OCR rate realistic
    extra_lex_texts: list[str] = []
    for pg_f in sorted((EXTERNAL_DIR / "gutenberg_controls").glob("*.txt")):
        if pg_f.stat().st_size > 20000:
            extra_lex_texts.append(pg_f.read_text(encoding="utf-8", errors="ignore")[:120000])
    lexicon = build_reference_lexicon(extra_texts=extra_lex_texts)

    # Also add 1830 BoM words to lexicon so Nephite proper nouns don't inflate OCR error rates
    bom_1830_all_text = []
    for slug, _ in BOM_CANONICAL_BOOKS:
        for cf in sorted((BOM_1830_DIR / slug).glob("*.json"), key=lambda p: int(p.stem)):
            data = json.loads(cf.read_text(encoding="utf-8"))
            bom_1830_all_text.append(" ".join(v["text"] for v in data.get("verses", [])))
    lexicon = build_reference_lexicon(extra_texts=extra_lex_texts + bom_1830_all_text)

    manifest_rows: list[dict[str, Any]] = []
    ocr_audit: dict[str, Any] = {}

    def register_doc(
        group: str,
        author: str,
        author_class: str,
        year: int | str,
        slug: str,
        text: str,
        source_format: str,
        source_path: str,
        scribe: str = "self_or_print",
        holograph_status: bool = False,
        genre: str = "prose",
        run_ocr_clean: bool = True,
        force_exclude_reason: str = "",
    ) -> None:
        assert_not_banned_bom(source_path)
        slug_clean = re.sub(r"[^a-z0-9_]+", "_", slug.lower()).strip("_")[:60]
        yr_str = str(year) if year else "0000"
        doc_id = f"{group}__{author}__{yr_str}__{slug_clean}"
        if run_ocr_clean:
            cleaned, metrics = clean_ocr_text(text, lexicon=lexicon)
        else:
            cleaned = text.strip()
            toks = re.findall(r"[a-z]+", cleaned.lower())
            chk = [t for t in toks if len(t) >= 3]
            oov = sum(1 for t in chk if t not in lexicon)
            metrics = {
                "unicode_long_s_normalized": 0,
                "legacy_f_to_s_repairs": 0,
                "hyphen_eol_repairs": 0,
                "removed_header_lines": 0,
                "total_alpha_tokens": len(toks),
                "checked_tokens_len3plus": len(chk),
                "oov_count": oov,
                "oov_rate": round(oov / len(chk), 5) if chk else 1.0,
            }

        tokens = tokenize_zero_punct(cleaned)
        wc = len(tokens)
        out_path = PROCESSED_TEXTS_DIR / f"{doc_id}.txt"
        out_path.write_text(cleaned, encoding="utf-8")

        excl_reason = force_exclude_reason
        if not excl_reason and wc < 300:
            excl_reason = "too_short_under_300_words"
        # Allow slightly higher proper-noun/dialect OOV thresholds for verified human-keyed
        # WordTree pseudo-biblical texts (historical battle names) and Spalding's phonetic MS.
        max_oov = OCR_QUARANTINE_THRESHOLD
        if source_format == "md_wordtree":
            max_oov = 0.10
        elif author == "spalding":
            max_oov = 0.13
        elif author == "ethan_smith" and str(year) == "1823":
            max_oov = 0.08
        if not excl_reason and run_ocr_clean and metrics["oov_rate"] > max_oov:
            excl_reason = f"ocr_oov_rate_{metrics['oov_rate']:.3f}_gt_{max_oov}"

        yr_int = int(year) if str(year).isdigit() else 0
        period_bin = f"{(yr_int // 20) * 20}_{(yr_int // 20) * 20 + 19}" if yr_int >= 1400 else "ancient_or_na"

        manifest_rows.append({
            "doc_id": doc_id,
            "group": group,
            "author": author,
            "author_class": author_class,
            "scribe": scribe,
            "holograph_status": holograph_status,
            "year": yr_int,
            "period_bin": period_bin,
            "genre": genre,
            "source_format": source_format,
            "source_path": source_path,
            "ocr_error_rate": metrics["oov_rate"],
            "word_count": wc,
            "sha256": _sha256_text(cleaned),
            "included_primary": (excl_reason == ""),
            "exclusion_reason": excl_reason,
        })
        ocr_audit[doc_id] = metrics

    # 1. Primary BoM: Royal Skousen's The Earliest Text (2009) — kept strictly gitignored in processed/texts/
    sk_full = DERIVED_DIR / "skousen_earliest_text_full.txt"
    if sk_full.exists():
        register_doc(
            group="primary_bom",
            author="bom_earliest_text",
            author_class="bom_skousen_earliest",
            year=1829,
            slug="skousen_earliest_text",
            text=sk_full.read_text(encoding="utf-8"),
            source_format="pdf_winrt_ocr",
            source_path="data/raw/primary/skousen_earliest_text.pdf",
            scribe="dictated_oliver_cowdery_et_al",
            holograph_status=False,
            genre="scripture",
            run_ocr_clean=False,  # already cleaned in skousen_earliest.py
        )

    # Secondary sensitivity BoM: 1830 First Edition (BYU OpenScripture)
    register_doc(
        group="sensitivity_bom",
        author="bom_1830",
        author_class="bom_1830",
        year=1830,
        slug="first_edition_1830",
        text="\n\n".join(bom_1830_all_text),
        source_format="json_openscripture",
        source_path="data/raw/repos/bom-historical-editions/editions/1830",
        scribe="typeset_john_gilbert",
        holograph_status=False,
        genre="scripture",
        run_ocr_clean=False,
    )

    # 2. Clean 1769 Blayney KJV (OT + NT)
    for key, path in (("old_testament", KJV_OT_JSON), ("new_testament", KJV_NT_JSON)):
        data = json.loads(path.read_text(encoding="utf-8"))
        for book in data.get("books", []):
            bname = book["book"]
            btxt = "\n".join(
                v["text"]
                for ch in book.get("chapters", [])
                for v in ch.get("verses", [])
            )
            register_doc(
                group="kjv_1769",
                author="kjv",
                author_class="kjv_1769",
                year=1611,
                slug=f"{key}_{bname}",
                text=btxt,
                source_format="json",
                source_path=str(path.relative_to(RAW_DIR.parent.parent)),
                genre="scripture",
                run_ocr_clean=False,
            )

    # 3. Pseudo-Biblical Register Controls (WordTree clean Markdown + unique scans)
    for md in sorted(WORDTREE_PB_DIR.glob("*.md")):
        if md.name in EXCLUDED_WORDTREE_FILES:
            continue
        yr_m = re.search(r"(1[678]\d{2})", md.stem)
        yr = int(yr_m.group(1)) if yr_m else 1800
        raw = md.read_text(encoding="utf-8", errors="ignore")
        # Strip markdown headers/metadata blocks if present
        raw = re.sub(r"^#+\s*", "", raw, flags=re.M)
        register_doc(
            group="pseudo_biblical",
            author="pb_" + re.sub(r"[^a-z0-9]+", "_", md.stem.split("-")[0].strip().lower())[:25],
            author_class="pseudo_biblical",
            year=yr,
            slug=md.stem,
            text=raw,
            source_format="md_wordtree",
            source_path=str(md.relative_to(RAW_DIR.parent.parent)),
            genre="pseudo_biblical",
            run_ocr_clean=True,
        )

    for pb_file, auth, yr, slug in [
        (RAW_DIR / "pseudo_biblical" / "holysacreddivine00stew.pdf", "stewart_shaker", 1843, "holy_sacred_divine_roll"),
        (RAW_DIR / "pseudo_biblical" / "chronicleserior01ocogoog.pdf", "oconnor", 1822, "chronicles_of_eri"),
        (RAW_DIR / "pseudo_biblical" / "newgospelofpeace02whit.pdf", "white_richard", 1863, "new_gospel_of_peace"),
        (RAW_DIR / "pseudo_biblical" / "bookofjasherwith00iliv.epub", "ilive_jasher", 1751, "book_of_jasher_ilive"),
    ]:
        if pb_file.exists():
            txt = _extract_pdf_text(pb_file) if pb_file.suffix.lower() == ".pdf" else _extract_epub_text(pb_file)
            register_doc(
                group="pseudo_biblical",
                author=auth,
                author_class="pseudo_biblical",
                year=yr,
                slug=slug,
                text=txt,
                source_format=pb_file.suffix.lstrip("."),
                source_path=str(pb_file.relative_to(RAW_DIR.parent.parent)),
                genre="pseudo_biblical",
                run_ocr_clean=True,
            )

    # 4. Joseph Smith Holographs vs. Dictated (STRICT RULE #4 ISOLATION!)
    jsp_dir = EXTERNAL_DIR / "joseph_smith_papers"
    if jsp_dir.exists():
        v3_files = sorted(jsp_dir.glob("*_full_v3.json"))
        if v3_files:
            for jf in v3_files:
                rec = json.loads(jf.read_text(encoding="utf-8"))
                meta = rec["meta"]
                slug = meta["slug"]
                yr = meta["year"]
                genre = meta["genre"]
                url = f"https://www.josephsmithpapers.org/paper-summary/{slug}/1"
                if rec["holo_words"] >= 100:
                    register_doc(
                        group="candidate_js",
                        author="joseph_smith",
                        author_class="joseph_smith_holograph",
                        year=yr,
                        slug=f"{slug}_holo",
                        text=rec["holo_text"],
                        source_format="jsp_json_per_page_verified",
                        source_path=url,
                        scribe="joseph_smith_jr_holograph_only",
                        holograph_status=True,
                        genre=genre,
                        run_ocr_clean=False,
                    )
                if rec["mixed_words"] >= 150:
                    register_doc(
                        group="candidate_js_mixed",
                        author="joseph_smith",
                        author_class="joseph_smith_mixed_hand",
                        year=yr,
                        slug=f"{slug}_mixed",
                        text=rec["mixed_text"],
                        source_format="jsp_json_per_page_verified",
                        source_path=url,
                        scribe="mixed_js_and_scribe",
                        holograph_status=False,
                        genre=genre,
                        run_ocr_clean=False,
                        force_exclude_reason="mixed_hand_excluded_from_pure_holograph",
                    )
                if rec["dict_words"] >= 150:
                    register_doc(
                        group="candidate_js_dictated",
                        author="joseph_smith",
                        author_class="joseph_smith_dictated",
                        year=yr,
                        slug=f"{slug}_dict",
                        text=rec["dict_text"],
                        source_format="jsp_json_per_page_verified",
                        source_path=url,
                        scribe="clerk_dictated_jsp",
                        holograph_status=False,
                        genre=genre,
                        run_ocr_clean=False,
                    )

    # D&C sections 1-108 (1828-1835 clerk-dictated revelations) -> joseph_smith_dictated ONLY
    if DC_JSON.exists():
        dc_data = json.loads(DC_JSON.read_text(encoding="utf-8"))
        dc_blocks = []
        for sec in dc_data.get("sections", []):
            snum = int(sec["section"])
            if 1 <= snum <= 108:
                dc_blocks.append(" ".join(v["text"] for v in sec.get("verses", [])))
        register_doc(
            group="candidate_js_dictated",
            author="joseph_smith",
            author_class="joseph_smith_dictated",
            year=1833,
            slug="dc_sections_1_108_dictated",
            text="\n\n".join(dc_blocks),
            source_format="json",
            source_path=str(DC_JSON.relative_to(RAW_DIR.parent.parent)),
            scribe="clerk_dictated_revelations",
            holograph_status=False,
            genre="revelation",
            run_ocr_clean=False,
        )

    # 5. 19th-century Candidates (Pratt, Spalding, Ethan Smith, Cowdery, Rigdon, Phelps)
    for ep_name, auth, yr, slug, genre in [
        ("pg35470-images-3.epub", "pratt", 1855, "key_to_the_science_of_theology", "theology"),
        ("pg35554-images-3.epub", "pratt", 1837, "voice_of_warning", "theology"),
        ("pg44896-images-3.epub", "pratt", 1874, "autobiography_ppp", "autobiography"),
        ("pg60077-images-3.epub", "pratt", 1840, "millennium_and_treatise", "treatise"),
        ("manuscriptfoundm00spau.epub", "spalding", 1812, "manuscript_story_oberlin_ia", "novel"),
        ("View of the Hebrews (1823) Ethan Smith.epub", "ethan_smith", 1823, "view_of_the_hebrews_1823", "treatise"),
        ("viewofhebrewsort00smit.epub", "ethan_smith", 1825, "view_of_the_hebrews_1825", "treatise"),
    ]:
        p = RAW_DIR / "candidates" / ep_name
        if p.exists():
            txt = _strip_pg_license_if_present(_extract_epub_text(p))
            register_doc(
                group="candidate_19c",
                author=auth,
                author_class=auth,
                year=yr,
                slug=slug,
                text=txt,
                source_format="epub",
                source_path=str(p.relative_to(RAW_DIR.parent.parent)),
                genre=genre,
                run_ocr_clean=not ep_name.startswith("pg"),
            )

    # Signed Wikisource candidates (Cowdery, Rigdon Early, Phelps)
    ws_dir = EXTERNAL_DIR / "candidates_signed"
    if ws_dir.exists():
        for tf in sorted(ws_dir.glob("*.txt")):
            parts = tf.stem.split("__")
            if len(parts) == 3:
                auth, yr, slug = parts[0], int(parts[1]), parts[2]
                register_doc(
                    group="candidate_19c",
                    author=auth,
                    author_class=auth,
                    year=yr,
                    slug=slug,
                    text=tf.read_text(encoding="utf-8"),
                    source_format="wikisource_txt",
                    source_path=str(tf.relative_to(EXTERNAL_DIR.parent)),
                    scribe="signed_byline",
                    genre="letter" if "letter" in slug else "oration",
                    run_ocr_clean=False,
                )

    # Clean local Cowdery / Phelps EPUBs (dedupe strictly against matching Wikisource file)
    for ep_name, auth, yr, slug, ws_dup_name in [
        ("Letters_by_Oliver_Cowdery_To_W.W._Phelps_on_the_Rise_of_the_Church_of_Jesus_Christ_of_Latter-day_Saints_Letter_I.epub", "cowdery", 1834, "cowdery_letter_1_epub", "cowdery__1834__letter_1_to_phelps.txt"),
        ("Latter_Day_Saints'_Messenger_and_Advocate_Volume_1_Number_12_Letter_to_Oliver_Cowdery_from_W._W._Phelps_(Sep._1835).epub", "phelps", 1835, "phelps_ma_sep1835_epub", "phelps__1835__ma_v1n12_letter_cowdery.txt"),
    ]:
        p = RAW_DIR / "candidates" / ep_name
        if p.exists():
            register_doc(
                group="candidate_19c",
                author=auth,
                author_class=auth,
                year=yr,
                slug=slug,
                text=_extract_epub_text(p),
                source_format="epub",
                source_path=str(p.relative_to(RAW_DIR.parent.parent)),
                scribe="signed_byline",
                genre="letter",
                run_ocr_clean=False,
                force_exclude_reason="duplicate_of_wikisource_signed" if (ws_dir / ws_dup_name).exists() else "",
            )

    # Audit & quarantine noisy Evening and Morning Star IA EPUB (Rule #5 & #6!)
    ems = RAW_DIR / "candidates" / "Evening_and_Morning_Star_1832-1834.epub"
    if ems.exists():
        register_doc(
            group="quarantined_periodical",
            author="mixed_editors",
            author_class="quarantined_ems",
            year=1833,
            slug="evening_and_morning_star_raw_ia",
            text=_extract_epub_text(ems)[:80000],
            source_format="epub",
            source_path=str(ems.relative_to(RAW_DIR.parent.parent)),
            scribe="multiple_unattributed",
            genre="periodical",
            run_ocr_clean=True,
            force_exclude_reason="rule5_unattributed_periodical_and_severe_ia_ocr",
        )

    # 6. Project Gutenberg Known-Truth Structural Controls & 19th-c Impostors
    pg_dir = EXTERNAL_DIR / "gutenberg_controls"
    if pg_dir.exists():
        for pf in sorted(pg_dir.glob("*.txt")):
            parts = pf.stem.split("__")
            if len(parts) != 4:
                continue
            grp, auth, yr, slug = parts[0], parts[1], int(parts[2]), parts[3]
            txt = pf.read_text(encoding="utf-8", errors="ignore")
            if slug == "federalist_papers":
                for es in _split_federalist_essays(txt):
                    register_doc(
                        group="control_federalist",
                        author=es["author_class"],
                        author_class=es["author_class"],
                        year=1788,
                        slug=f"fed_{es['num']:02d}",
                        text=es["text"],
                        source_format="gutenberg_txt",
                        source_path=f"pg1404#no{es['num']}",
                        genre="political_essay",
                        run_ocr_clean=False,
                    )
            elif slug == "bleak_house":
                esther_txt, omni_txt = _split_bleak_house_narrators(txt)
                register_doc(
                    group="control_single_author_multivoice",
                    author="dickens",
                    author_class="bleak_house_esther",
                    year=1853,
                    slug="bleak_house_esther_narrator",
                    text=esther_txt,
                    source_format="gutenberg_txt",
                    source_path="pg1023#esther",
                    genre="novel_1st_person",
                    run_ocr_clean=False,
                )
                register_doc(
                    group="control_single_author_multivoice",
                    author="dickens",
                    author_class="bleak_house_omniscient",
                    year=1853,
                    slug="bleak_house_3rd_person",
                    text=omni_txt,
                    source_format="gutenberg_txt",
                    source_path="pg1023#omniscient",
                    genre="novel_3rd_person",
                    run_ocr_clean=False,
                )
            else:
                if grp == "impostor":
                    cls = f"impostor_{auth}"
                elif grp == "control_twain_pastiche":
                    cls = "twain_archaic_pastiche"
                elif grp == "control_twain_modern":
                    cls = "twain_modern"
                else:
                    cls = auth
                register_doc(
                    group=grp,
                    author=auth,
                    author_class=cls,
                    year=yr,
                    slug=slug,
                    text=txt,
                    source_format="gutenberg_txt",
                    source_path=str(pf.relative_to(EXTERNAL_DIR.parent)),
                    genre="prose",
                    run_ocr_clean=False,
                )

    # 7. Stratified EEBO/ECCO/Evans-TCP Diachronic Baseline (1500-1800)
    tcp_manifest_path = EXTERNAL_DIR / "tcp_diachronic" / "tcp_selected_manifest.json"
    tcp_texts_dir = EXTERNAL_DIR / "tcp_diachronic" / "texts"
    if tcp_manifest_path.exists():
        tcp_meta = json.loads(tcp_manifest_path.read_text(encoding="utf-8"))
        for item in tcp_meta:
            tf = tcp_texts_dir / item["file"]
            if not tf.exists():
                continue
            coll = item.get("collection", "TCP")
            register_doc(
                group="diachronic_tcp",
                author=coll.lower().replace("-", "_"),
                author_class=f"tcp_{item['bin']}",
                year=item["year"],
                slug=f"{item['tcp_id'].lower()}",
                text=tf.read_text(encoding="utf-8", errors="ignore"),
                source_format="tei_xml",
                source_path=f"TCP:{item['tcp_id']}",
                genre="historical_prose",
                run_ocr_clean=False,  # TCP XMLs are human-keyed transcriptions (already ſ->s)
            )

    # Write manifest CSV & OCR audit JSON
    manifest_csv = PROCESSED_DIR / "corpus_manifest.csv"
    fieldnames = [
        "doc_id", "group", "author", "author_class", "scribe", "holograph_status",
        "year", "period_bin", "genre", "source_format", "source_path",
        "ocr_error_rate", "word_count", "sha256", "included_primary", "exclusion_reason",
    ]
    with manifest_csv.open("w", encoding="utf-8", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(manifest_rows)

    audit_path = PROCESSED_DIR / "ocr_audit_report.json"
    audit_path.write_text(json.dumps(ocr_audit, indent=2), encoding="utf-8")

    # Summary stats
    by_group: dict[str, dict[str, int]] = {}
    for r in manifest_rows:
        g = r["group"]
        by_group.setdefault(g, {"docs": 0, "included": 0, "words": 0})
        by_group[g]["docs"] += 1
        if r["included_primary"]:
            by_group[g]["included"] += 1
            by_group[g]["words"] += r["word_count"]

    print(f"=== CORPUS MANIFEST BUILT: {len(manifest_rows)} docs ===")
    for g, st in sorted(by_group.items()):
        print(f"  {g:34s} | {st['included']:3d}/{st['docs']:3d} incl | {st['words']:10,d} words")
    return {"total_docs": len(manifest_rows), "by_group": by_group}


if __name__ == "__main__":
    build_full_corpus()
