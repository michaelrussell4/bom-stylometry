"""1769 Blayney KJV quotation aligner and high-frequency formula masker.

Enforces Hard Data Hygiene Rule #3:
Runs every experiment on two parallel pipelines:
- Pipeline A (Raw): punctuation stripped, case normalized.
- Pipeline B (Controlled): extended KJV biblical quotations (~17,300+ words aligned
  against 1769 Blayney KJV) AND high-frequency boilerplate formulas
  ('and it came to pass', etc.) masked/removed.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from bom_stylometry.clean.tokenizer import tokenize_zero_punct
from bom_stylometry.constants import KJV_NT_JSON, KJV_OT_JSON

# Formula regex run on space-joined zero-punctuation token strings
_FORMULA_PATTERNS = [
    (
        "came_to_pass_lead_that",
        re.compile(r"\b(?:and|for|wherefore|now|behold|but|yea|thus|so)\s+it\s+came\s+to\s+pass\s+that\b"),
    ),
    (
        "came_to_pass_lead",
        re.compile(r"\b(?:and|for|wherefore|now|behold|but|yea|thus|so)\s+it\s+came\s+to\s+pass\b"),
    ),
    (
        "came_to_pass_bare_that",
        re.compile(r"\bit\s+came\s+to\s+pass\s+that\b"),
    ),
    (
        "came_to_pass_bare",
        re.compile(r"\bit\s+came\s+to\s+pass\b"),
    ),
]


def load_kjv_1769_tokens() -> tuple[list[str], list[tuple[str, int, int]]]:
    """Load clean 1769 KJV (OT + NT) into a flat zero-punct token stream with book spans."""
    all_tokens: list[str] = []
    book_spans: list[tuple[str, int, int]] = []
    for path in (KJV_OT_JSON, KJV_NT_JSON):
        data = json.loads(path.read_text(encoding="utf-8"))
        for book in data.get("books", []):
            bname = book["book"]
            start = len(all_tokens)
            for ch in book.get("chapters", []):
                for v in ch.get("verses", []):
                    all_tokens.extend(tokenize_zero_punct(v.get("text", "")))
            book_spans.append((bname, start, len(all_tokens)))
    return all_tokens, book_spans


class KJVAligner:
    """Fast 6-gram seed + gap-tolerant local extension aligner against 1769 KJV."""

    def __init__(self, seed_n: int = 6, max_gap: int = 4, min_span_words: int = 10) -> None:
        self.seed_n = seed_n
        self.max_gap = max_gap
        self.min_span_words = min_span_words
        self.kjv_tokens, self.book_spans = load_kjv_1769_tokens()
        # Index 6-grams -> list of up to 25 positions in KJV
        self.index: dict[tuple[str, ...], list[int]] = {}
        n = seed_n
        toks = self.kjv_tokens
        for i in range(len(toks) - n + 1):
            ng = tuple(toks[i : i + n])
            lst = self.index.get(ng)
            if lst is None:
                self.index[ng] = [i]
            elif len(lst) < 25:
                lst.append(i)

    def _kjv_book_at(self, pos: int) -> str:
        for bname, s, e in self.book_spans:
            if s <= pos < e:
                return bname
        return "KJV"

    def find_quoted_spans(self, tokens: list[str]) -> list[dict[str, Any]]:
        """Find extended KJV quotation spans [start, end) in a zero-punct token list."""
        n = self.seed_n
        if len(tokens) < self.min_span_words:
            return []

        # Collect matched token indices + supporting KJV book
        hit_positions: list[tuple[int, int, str]] = []  # (tok_start, tok_end, kjv_book)
        i = 0
        while i <= len(tokens) - n:
            ng = tuple(tokens[i : i + n])
            positions = self.index.get(ng)
            if positions:
                hit_positions.append((i, i + n, self._kjv_book_at(positions[0])))
                i += 1
            else:
                i += 1

        if not hit_positions:
            return []

        # Merge overlapping or nearby seed hits separated by <= max_gap tokens
        merged: list[dict[str, Any]] = []
        cur_s, cur_e, cur_book = hit_positions[0]
        book_votes: dict[str, int] = {cur_book: 1}
        for s, e, bk in hit_positions[1:]:
            if s <= cur_e + self.max_gap:
                if e > cur_e:
                    cur_e = e
                book_votes[bk] = book_votes.get(bk, 0) + 1
            else:
                if cur_e - cur_s >= self.min_span_words:
                    top_bk = max(book_votes.items(), key=lambda kv: kv[1])[0]
                    merged.append({
                        "start": cur_s,
                        "end": cur_e,
                        "length": cur_e - cur_s,
                        "kjv_book": top_bk,
                    })
                cur_s, cur_e = s, e
                book_votes = {bk: 1}
        if cur_e - cur_s >= self.min_span_words:
            top_bk = max(book_votes.items(), key=lambda kv: kv[1])[0]
            merged.append({
                "start": cur_s,
                "end": cur_e,
                "length": cur_e - cur_s,
                "kjv_book": top_bk,
            })

        return merged

    def mask_tokens(self, tokens: list[str]) -> tuple[list[str], dict[str, Any]]:
        """Remove extended KJV quotation spans AND boilerplate formulas.

        Returns (controlled_tokens, mask_stats).
        """
        spans = self.find_quoted_spans(tokens)
        is_kjv = [False] * len(tokens)
        for sp in spans:
            for idx in range(sp["start"], sp["end"]):
                is_kjv[idx] = True

        after_kjv = [tok for tok, flag in zip(tokens, is_kjv) if not flag]
        kjv_masked_words = len(tokens) - len(after_kjv)

        controlled, formula_stats = strip_formulas(after_kjv)
        stats = {
            "raw_words": len(tokens),
            "kjv_spans_count": len(spans),
            "kjv_masked_words": kjv_masked_words,
            "formula_removed_occurrences": formula_stats["total_occurrences"],
            "formula_removed_words": formula_stats["removed_words"],
            "formula_breakdown": formula_stats["breakdown"],
            "controlled_words": len(controlled),
            "spans": spans,
        }
        return controlled, stats


def strip_formulas(tokens: list[str]) -> tuple[list[str], dict[str, Any]]:
    """Remove 'it came to pass' formula variants from a zero-punct token stream."""
    joined = " ".join(tokens)
    breakdown: dict[str, int] = {}
    total_occ = 0
    for name, pat in _FORMULA_PATTERNS:
        matches = len(pat.findall(joined))
        if matches:
            breakdown[name] = matches
            total_occ += matches
            joined = pat.sub(" ", joined)
    out = joined.split()
    return out, {
        "total_occurrences": total_occ,
        "removed_words": len(tokens) - len(out),
        "breakdown": breakdown,
    }
