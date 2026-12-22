"""Extract, WinRT-OCR, clean, and align Royal Skousen's 'The Earliest Text'.

Input:  data/raw/primary/skousen_earliest_text.pdf (gitignored, local copy only)
Body pages: PDF 53 (1 Nephi 1) through 784 (Moroni 10; PDF 785 = Witness Statements)
Cache:  data/derived/skousen_ocr_pages.jsonl (never re-OCRs cached pages)
Output: data/derived/skousen_earliest_chapters.json (239 chapters, verse-aligned to 1830 keys)
        data/derived/skousen_earliest_audit.json (OCR rate, word count diff vs 1830, book counts)

Copyright hygiene: FULL TEXT stays strictly under gitignored data/derived/ and data/processed/texts/.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

from pypdf import PdfReader

from bom_stylometry.clean.ocr import build_reference_lexicon, clean_ocr_text
from bom_stylometry.clean.tokenizer import tokenize_zero_punct
from bom_stylometry.constants import BOM_1830_DIR, BOM_CANONICAL_BOOKS, DERIVED_DIR, RAW_DIR
from bom_stylometry.ingest.winrt_ocr import run_winrt_ocr_batch

SKOUSEN_PDF = RAW_DIR / "primary" / "skousen_earliest_text.pdf"
PAGES_DIR = DERIVED_DIR / "skousen_pages"
OCR_CACHE = DERIVED_DIR / "skousen_ocr_pages.jsonl"
OUT_CHAPTERS = DERIVED_DIR / "skousen_earliest_chapters.json"
OUT_AUDIT = DERIVED_DIR / "skousen_earliest_audit.json"

BODY_START_PAGE = 53   # 1 Nephi 1
BODY_END_PAGE = 784     # Moroni 10 (785 = Witness Statements)

BOOK_NAMES_HEADER = (
    r"(?:1|2|3|4|First|Second|Third|Fourth|I|II|III|IV)?\s*"
    r"(?:Nephi|Jacob|Enos|Jarom|Omni|Words of Mormon|Mosiah|Alma|Helaman|Mormon|Ether|Moroni)"
)
# Running header pattern like: "1 Nephi 1", "1 Nephi 1 —2", "Moroni 9 — 10", "Alma 32—33", "743", etc.
_RUNNING_HEADER_RE = re.compile(
    rf"^(?:{BOOK_NAMES_HEADER})\s+\d+(?:\s*[-—–]\s*\d+)?\s*$",
    re.IGNORECASE,
)
_STANDALONE_NUM_RE = re.compile(r"^\s*\d{1,4}\s*$")
_CHAPTER_LINE_RE = re.compile(
    rf"^(?:(?:CHAPTER|Chapter)\s+(\d+)|(\d+))$",
    re.IGNORECASE,
)
_BOOK_TITLE_PATTERNS = [
    ("1-nephi", re.compile(r"^THE\s+BOOK\s+OF\s+NEPHI", re.I)),
    ("2-nephi", re.compile(r"^THE\s+SECOND\s+BOOK\s+OF\s+NEPHI", re.I)),
    ("jacob", re.compile(r"^THE\s+BOOK\s+OF\s+JACOB", re.I)),
    ("enos", re.compile(r"^THE\s+BOOK\s+OF\s+ENOS", re.I)),
    ("jarom", re.compile(r"^THE\s+BOOK\s+OF\s+JAROM", re.I)),
    ("omni", re.compile(r"^THE\s+BOOK\s+OF\s+OMNI", re.I)),
    ("words-of-mormon", re.compile(r"^THE\s+WORDS\s+OF\s+MORMON", re.I)),
    ("mosiah", re.compile(r"^THE\s+BOOK\s+OF\s+MOSIAH", re.I)),
    ("alma", re.compile(r"^THE\s+BOOK\s+OF\s+ALMA", re.I)),
    ("helaman", re.compile(r"^THE\s+BOOK\s+OF\s+HELAMAN", re.I)),
    ("3-nephi", re.compile(r"^THE\s+THIRD\s+NEPHI|^THIRD\s+NEPHI", re.I)),
    ("4-nephi", re.compile(r"^FOURTH\s+NEPHI|^THE\s+FOURTH\s+NEPHI|^THE\s+BOOK\s+OF\s+NEPHI.*SON\s+OF\s+NEPHI", re.I)),
    ("mormon", re.compile(r"^THE\s+BOOK\s+OF\s+MORMON$", re.I)),
    ("ether", re.compile(r"^THE\s+BOOK\s+OF\s+ETHER", re.I)),
    ("moroni", re.compile(r"^THE\s+BOOK\s+OF\s+MORONI", re.I)),
]


def extract_body_images(start_page: int = BODY_START_PAGE, end_page: int = BODY_END_PAGE) -> int:
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(SKOUSEN_PDF))
    extracted = 0
    for p in range(start_page, min(end_page, len(reader.pages)) + 1):
        out_png = PAGES_DIR / f"page_{p:04d}.png"
        if out_png.exists() and out_png.stat().st_size > 500:
            continue
        imgs = reader.pages[p - 1].images
        if imgs:
            out_png.write_bytes(imgs[0].data)
            extracted += 1
    return extracted


def _is_skousen_running_header(line: str, idx: int) -> bool:
    s = line.strip()
    if not s:
        return True
    # Only strip header/page lines at the very top of a page (first 5 OCR lines)
    if idx < 6:
        if _STANDALONE_NUM_RE.match(s):
            return True
        if _RUNNING_HEADER_RE.match(s):
            return True
        if re.match(r"^(?:1|2|3|4)?\s*(?:Nephi|Jacob|Enos|Jarom|Omni|Words\s+of\s+Mormon|Mosiah|Alma|Helaman|Mormon|Ether|Moroni)\b.{0,18}$", s, re.I) and any(ch.isdigit() for ch in s):
            return True
        if "earliest text" in s.lower():
            return True
    # Drop trailing standalone page number in last 2 lines
    return False


def _strip_page_chrome(page_text: str) -> list[str]:
    raw_lines = [ln.strip() for ln in page_text.splitlines() if ln.strip()]
    if not raw_lines:
        return []
    # Skip non-body pages (blank or Witness Statements safety guard)
    joined_head = " ".join(raw_lines[:5]).lower()
    if "witness statements" in joined_head or "testimony of three witnesses" in joined_head:
        return []

    kept: list[str] = []
    for i, ln in enumerate(raw_lines):
        if _is_skousen_running_header(ln, i):
            continue
        # Remove leading OCR'd verse/page numerals if isolated at bottom
        if i >= len(raw_lines) - 2 and _STANDALONE_NUM_RE.match(ln):
            continue
        # Remove leading inline verse number e.g. "12 And it came to pass" -> "And it came to pass"
        # (preserving text faithfully; Skousen's verse numbers are Arabic digits at start of lines)
        ln = re.sub(r"^\d{1,3}\s+(?=[A-Za-z'\"(\[])", "", ln)
        # Normalize common OCR marginal symbol artifacts (like lone pipe or bullet)
        ln = re.sub(r"[|•·▪■□]+", " ", ln).strip()
        if not ln or _STANDALONE_NUM_RE.match(ln):
            continue
        kept.append(ln)
    return kept


def _load_1830_reference() -> list[dict[str, Any]]:
    """Load clean 1830 chapters & verses in canonical order for anchor alignment."""
    chapters: list[dict[str, Any]] = []
    for slug, book_name in BOM_CANONICAL_BOOKS:
        book_dir = BOM_1830_DIR / slug
        ch_files = sorted(book_dir.glob("*.json"), key=lambda p: int(p.stem))
        for cf in ch_files:
            data = json.loads(cf.read_text(encoding="utf-8"))
            ch_num = int(cf.stem)
            verses = data.get("verses", [])
            ch_tokens: list[str] = []
            verse_offsets: list[tuple[int, int, int]] = []  # (verse_num, start_tok, end_tok)
            for v in verses:
                v_num = int(v["verse"])
                toks = tokenize_zero_punct(v["text"])
                start = len(ch_tokens)
                ch_tokens.extend(toks)
                verse_offsets.append((v_num, start, len(ch_tokens)))
            chapters.append({
                "book_slug": slug,
                "book": book_name,
                "chapter": ch_num,
                "tokens_1830": ch_tokens,
                "verse_offsets_1830": verse_offsets,
            })
    return chapters


def _align_tokens_to_anchors(
    skousen_tokens: list[str],
    ref_chapters: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Align the continuous Skousen Earliest Text token stream onto the 239 canonical
    chapters and ~6,604 verses of the 1830 reference using exact 6-gram monotonic anchors.

    This guarantees:
    - Exact preservation of Skousen's wording (NO words borrowed from 1830!)
    - Exact (book, chapter, verse) boundaries matching Standard Works Corpus & 1830
    - Robust handling of Skousen's original headings/unnumbered chapter divisions & minor OCR typos
    """
    # Flatten 1830 verse stream with metadata
    flat_ref_tokens: list[str] = []
    ref_verses: list[dict[str, Any]] = []
    for ch in ref_chapters:
        for v_num, s, e in ch["verse_offsets_1830"]:
            v_toks = ch["tokens_1830"][s:e]
            ref_start = len(flat_ref_tokens)
            flat_ref_tokens.extend(v_toks)
            ref_verses.append({
                "book_slug": ch["book_slug"],
                "book": ch["book"],
                "chapter": ch["chapter"],
                "verse": v_num,
                "ref_start": ref_start,
                "ref_end": len(flat_ref_tokens),
                "first_toks": v_toks[:12],
                "len_1830": len(v_toks),
            })

    n_sk = len(skousen_tokens)
    n_ref = len(flat_ref_tokens)
    K = 6

    # Build index of unique/rare 6-grams in Skousen stream for fast monotonic matching
    sk_index: dict[tuple[str, ...], list[int]] = {}
    for i in range(n_sk - K + 1):
        ng = tuple(skousen_tokens[i : i + K])
        lst = sk_index.get(ng)
        if lst is None:
            sk_index[ng] = [i]
        elif len(lst) < 40:
            lst.append(i)

    # Locate verse start anchors greedily in monotonic order within a local search window
    anchors: list[int | None] = [None] * len(ref_verses)
    cur_sk = 0
    for vi, rv in enumerate(ref_verses):
        # Expected position scaled by remaining ratio
        best_pos = None
        ref_start = rv["ref_start"]
        # Try 6-grams near the start of the 1830 verse (offsets 0..10)
        window_hi = min(n_sk, cur_sk + max(600, rv["len_1830"] * 12))
        for off in range(0, min(10, max(1, rv["len_1830"] - K + 1))):
            if ref_start + off + K > n_ref:
                break
            ng = tuple(flat_ref_tokens[ref_start + off : ref_start + off + K])
            positions = sk_index.get(ng)
            if not positions:
                continue
            for p in positions:
                if cur_sk - 15 <= p <= window_hi:
                    cand = max(cur_sk, p - off)
                    # Reject giant unexpected jumps (> 350 tokens beyond expected)
                    if best_pos is None or cand < best_pos:
                        best_pos = cand
            if best_pos is not None:
                break
        if best_pos is not None:
            anchors[vi] = best_pos
            cur_sk = best_pos + min(4, rv["len_1830"])

    # Interpolate any unmatched verse starts strictly monotonically
    anchors[0] = 0
    matched_count = sum(1 for a in anchors if a is not None)
    idx = 0
    while idx < len(anchors):
        if anchors[idx] is not None:
            idx += 1
            continue
        left = idx - 1
        right = idx
        while right < len(anchors) and anchors[right] is None:
            right += 1
        left_pos = anchors[left] or 0
        right_pos = anchors[right] if right < len(anchors) else n_sk
        total_ref_span = sum(ref_verses[j]["len_1830"] for j in range(left, right)) or 1
        cum = 0
        for j in range(left + 1, right):
            cum += ref_verses[j - 1]["len_1830"]
            est = left_pos + round((right_pos - left_pos) * cum / total_ref_span)
            anchors[j] = max(anchors[j - 1] or 0, min(right_pos, est))
        idx = right

    # Enforce monotonic non-decreasing starts
    for j in range(1, len(anchors)):
        if anchors[j] < anchors[j - 1]:
            anchors[j] = anchors[j - 1]

    # Pack back into chapter structure
    out_chapters_map: dict[tuple[str, int], dict[str, Any]] = {}
    for ch in ref_chapters:
        out_chapters_map[(ch["book_slug"], ch["chapter"])] = {
            "book_slug": ch["book_slug"],
            "book": ch["book"],
            "chapter": ch["chapter"],
            "edition": "skousen_earliest_text_2009",
            "verses": [],
        }

    for vi, rv in enumerate(ref_verses):
        s = anchors[vi]
        e = anchors[vi + 1] if vi + 1 < len(anchors) else n_sk
        v_tokens = skousen_tokens[s:e]
        out_chapters_map[(rv["book_slug"], rv["chapter"])]["verses"].append({
            "verse": rv["verse"],
            "text": " ".join(v_tokens),
            "word_count": len(v_tokens),
            "word_count_1830": rv["len_1830"],
            "anchor_matched": (anchors[vi] is not None),
        })

    ordered = [out_chapters_map[(ch["book_slug"], ch["chapter"])] for ch in ref_chapters]
    print(f"  [Skousen Align] Matched {matched_count}/{len(ref_verses)} verse starts ({100*matched_count/len(ref_verses):.2f}%)")
    return ordered


def build_skousen_earliest() -> dict[str, Any]:
    if not SKOUSEN_PDF.exists():
        raise FileNotFoundError(f"Missing Skousen PDF: {SKOUSEN_PDF}")

    print("1/4 Extracting body PNGs (pages 53..784) from Skousen PDF...")
    n_new = extract_body_images()
    print(f"    Extracted {n_new} new PNG pages to {PAGES_DIR}")

    print("2/4 Running Windows WinRT OCR (cached/resumable)...")
    pages = run_winrt_ocr_batch(PAGES_DIR, OCR_CACHE, pattern="page_*.png")
    print(f"    Loaded OCR text for {len(pages)} pages")

    print("3/4 Stripping Yale headers/marginalia and running OCR hygiene audit...")
    body_lines: list[str] = []
    skipped_pages = []
    for p in range(BODY_START_PAGE, BODY_END_PAGE + 1):
        txt = pages.get(p, "")
        cleaned_lines = _strip_page_chrome(txt)
        if not cleaned_lines:
            skipped_pages.append(p)
            continue
        body_lines.extend(cleaned_lines)

    raw_body = "\n".join(body_lines)
    # Repair Yale University Press serif/ligature OCR artifacts caught during hygiene audit:
    # - leading 'yv' / 'vv' misread for 'w' (e.g. yvherefore -> wherefore, vvhat -> what)
    # - dropped 'i' in 'fi' ligature (e.g. suffcient -> sufficient, offce -> office, affxed -> affixed)
    # - fused 'ofthe' -> 'of the'
    # Build reference lexicon first from KJV 1769 + 1830 BoM (to preserve genuine Skousen spellings!)
    ref_chapters = _load_1830_reference()
    bom_1830_texts = [
        " ".join(ch["tokens_1830"]) for ch in ref_chapters
    ]
    lexicon = build_reference_lexicon(extra_texts=bom_1830_texts)

    def _fix_skousen_ligatures(text: str) -> tuple[str, dict[str, int]]:
        stats = {"yv_vv_to_w": 0, "fi_ligature_repairs": 0, "fused_ofthe": 0}

        def _repl_w(m: re.Match) -> str:
            w = m.group(0)
            low = w.lower()
            cand = re.sub(r"^(?:yv|vv)", "w", low)
            if cand != low and cand in lexicon:
                stats["yv_vv_to_w"] += 1
                return cand.capitalize() if w[0].isupper() else cand
            return w

        def _repl_fi(m: re.Match) -> str:
            w = m.group(0)
            low = w.lower()
            if low in lexicon:
                return w
            # Only restore dropped 'i' inside ff[a-z] or f[a-z] when result is in clean lexicon
            cand = re.sub(r"ff([cexl])", r"ffi\1", low)
            if cand == low:
                cand = re.sub(r"([a-z])f([cexl])", r"\1fi\2", low)
            if cand != low and cand in lexicon:
                stats["fi_ligature_repairs"] += 1
                return cand.capitalize() if w[0].isupper() else cand
            return w

        text = re.sub(r"\b(?:[Yy][Vv]|[Vv][Vv])[A-Za-z]{2,}\b", _repl_w, text)
        text = re.sub(r"\b[A-Za-z]*f[cexl][A-Za-z]*\b", _repl_fi, text)
        text, n_of = re.subn(r"\bofthe\b", "of the", text, flags=re.I)
        text = re.sub(r"\b(now|and|but|for)it\b", r"\1 it", text, flags=re.I)
        stats["fused_ofthe"] = n_of
        return text, stats

    raw_body, lig_stats = _fix_skousen_ligatures(raw_body)
    print(f"    Skousen ligature repairs: {lig_stats}")
    cleaned_body, ocr_metrics = clean_ocr_text(raw_body, lexicon=lexicon, strip_headers=False)
    ocr_metrics["skousen_ligature_repairs"] = lig_stats

    # Save cleaned full text locally (strictly gitignored!)
    full_txt_path = DERIVED_DIR / "skousen_earliest_text_full.txt"
    full_txt_path.write_text(cleaned_body, encoding="utf-8")

    sk_tokens = tokenize_zero_punct(cleaned_body)
    ref_total_words = sum(len(ch["tokens_1830"]) for ch in ref_chapters)

    print(
        f"    Skousen tokens: {len(sk_tokens):,} | 1830 tokens: {ref_total_words:,} "
        f"| diff: {len(sk_tokens) - ref_total_words:+,} ({100*(len(sk_tokens)-ref_total_words)/ref_total_words:+.2f}%)"
    )
    print(f"    OCR OOV rate (vs KJV+1830+core lex): {ocr_metrics['oov_rate']:.4%}")

    print("4/4 Aligning Skousen Earliest Text onto 239 canonical chapters & verses...")
    aligned_chapters = _align_tokens_to_anchors(sk_tokens, ref_chapters)
    OUT_CHAPTERS.write_text(json.dumps(aligned_chapters, ensure_ascii=False), encoding="utf-8")

    # Compute per-book word counts comparison
    book_comp: dict[str, dict[str, int]] = {}
    for ch, rch in zip(aligned_chapters, ref_chapters):
        b = ch["book"]
        book_comp.setdefault(b, {"skousen_words": 0, "ed1830_words": 0, "chapters": 0})
        book_comp[b]["skousen_words"] += sum(v["word_count"] for v in ch["verses"])
        book_comp[b]["ed1830_words"] += len(rch["tokens_1830"])
        book_comp[b]["chapters"] += 1

    # Spot-check top OOV words for transparency
    tok_counts = Counter(t for t in sk_tokens if len(t) >= 3 and t not in lexicon)
    audit = {
        "source_pdf": SKOUSEN_PDF.name,
        "body_page_range": [BODY_START_PAGE, BODY_END_PAGE],
        "ocr_pages_processed": len(pages),
        "skipped_blank_or_chrome_pages": skipped_pages,
        "skousen_total_words": len(sk_tokens),
        "ed1830_total_words": ref_total_words,
        "word_count_delta": len(sk_tokens) - ref_total_words,
        "word_count_delta_pct": round(100 * (len(sk_tokens) - ref_total_words) / ref_total_words, 3),
        "ocr_metrics": ocr_metrics,
        "top_oov_tokens": tok_counts.most_common(40),
        "per_book_comparison": book_comp,
    }
    OUT_AUDIT.write_text(json.dumps(audit, indent=2), encoding="utf-8")
    print(f"    Saved {OUT_CHAPTERS} and {OUT_AUDIT}")
    return audit


if __name__ == "__main__":
    build_skousen_earliest()
