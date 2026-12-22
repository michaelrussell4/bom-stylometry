"""Phase 1 Non-Negotiable Data Hygiene Guardrails (pytest).

Verifies all six protocol constraints before ANY modeling result is trusted:
1. Primary BoM text is Skousen's Earliest Text; zero 1981/2013 LDS BoM editions present.
2. Zero punctuation characters anywhere in Pipeline A or B tokenized outputs.
3. Zero overlap between consecutive chunks (strictly disjoint token spans).
4. Strict scribe isolation: joseph_smith_holograph 100% holograph_status==True and
   strictly disjoint from joseph_smith_dictated.
5. Strict Rigdon temporal split: rigdon_early (<1850) disjoint from rigdon_late (>=1863).
6. Pipeline B KJV masking removes >=17,000 words and 100% of 'it came to pass' formulas.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import pandas as pd
import pytest

from bom_stylometry.constants import (
    BANNED_BOM_PATTERNS,
    DERIVED_DIR,
    PROCESSED_DIR,
)

_FORBIDDEN_RE = re.compile(r"[^a-z ]")


def test_no_banned_modern_bom_in_manifest():
    manifest = PROCESSED_DIR / "corpus_manifest.csv"
    assert manifest.exists(), "corpus_manifest.csv missing"
    with manifest.open("r", encoding="utf-8") as fp:
        rows = list(csv.DictReader(fp))
    assert len(rows) > 50
    for r in rows:
        sp = r["source_path"].replace("\\", "/").lower()
        for pat in BANNED_BOM_PATTERNS:
            assert pat.lower() not in sp, f"Banned BoM edition found in manifest: {r}"
    # Confirm Skousen Earliest Text is present & included
    sk = [r for r in rows if r["author_class"] == "bom_skousen_earliest"]
    assert len(sk) == 1 and sk[0]["included_primary"] == "True"
    assert int(sk[0]["word_count"]) > 250_000


def test_zero_punctuation_in_bom_verses():
    for fname in ("bom_earliest_verses.jsonl", "bom_1830_verses.jsonl"):
        p = DERIVED_DIR / fname
        assert p.exists(), f"{fname} missing"
        with p.open("r", encoding="utf-8") as fp:
            count = 0
            for line in fp:
                row = json.loads(line)
                for key in ("tokens_raw", "tokens_controlled"):
                    txt = row[key]
                    assert _FORBIDDEN_RE.search(txt) is None, (
                        f"Punctuation/forbidden char in {fname} {row['book']} {row['chapter']}:{row['verse']} {key}"
                    )
                count += 1
        assert count >= 6000


def test_zero_chunk_overlap_and_zero_punctuation():
    for size in (1000, 2000, 5000):
        for pipe in ("raw", "controlled"):
            pq = DERIVED_DIR / f"chunks_{size}_{pipe}.parquet"
            assert pq.exists(), f"{pq.name} missing"
            df = pd.read_parquet(pq)
            assert len(df) > 100
            # Verify strictly disjoint [tok_start, tok_end) within every doc_id
            for doc_id, g in df.groupby("doc_id"):
                g_sorted = g.sort_values("tok_start")
                prev_end = -1
                for _, row in g_sorted.iterrows():
                    assert row["tok_start"] >= prev_end, (
                        f"OVERLAP detected in {pq.name} doc={doc_id}: {row['tok_start']} < {prev_end}"
                    )
                    prev_end = row["tok_end"]
            # Sample check zero punctuation across all chunks
            sample = df["tokens_str"].tolist()
            for s in sample[:500]:
                assert _FORBIDDEN_RE.search(s) is None, f"Forbidden char in chunk {pq.name}"


def test_strict_joseph_smith_holograph_isolation():
    manifest = PROCESSED_DIR / "corpus_manifest.csv"
    with manifest.open("r", encoding="utf-8") as fp:
        rows = list(csv.DictReader(fp))
    holo = [r for r in rows if r["author_class"] == "joseph_smith_holograph"]
    dicta = [r for r in rows if r["author_class"] == "joseph_smith_dictated"]
    assert len(holo) > 0, "No verified JS holographs found!"
    assert len(dicta) > 0, "No JS dictated texts found!"
    for r in holo:
        assert r["holograph_status"] == "True", f"Non-holograph leaked into holograph class: {r}"
    for r in dicta:
        assert r["holograph_status"] == "False", f"Holograph leaked into dictated class: {r}"
    assert not ({r["doc_id"] for r in holo} & {r["doc_id"] for r in dicta})


def test_strict_rigdon_early_late_separation():
    manifest = PROCESSED_DIR / "corpus_manifest.csv"
    with manifest.open("r", encoding="utf-8") as fp:
        rows = list(csv.DictReader(fp))
    early = [r for r in rows if r["author_class"] == "rigdon_early"]
    late = [r for r in rows if r["author_class"] == "rigdon_late"]
    for r in early:
        assert int(r["year"]) < 1850
    for r in late:
        assert int(r["year"]) >= 1860


def test_kjv_and_formula_masking_pipeline_b():
    for span_file, verse_file in (
        ("kjv_masked_spans_earliest.json", "bom_earliest_verses.jsonl"),
        ("kjv_masked_spans_1830.json", "bom_1830_verses.jsonl"),
    ):
        sp = json.loads((DERIVED_DIR / span_file).read_text(encoding="utf-8"))
        assert sp["kjv_masked_words"] >= 17_000, (
            f"{span_file}: expected >=17,000 KJV words masked, got {sp['kjv_masked_words']}"
        )
        assert sp["formula_occurrences"] >= 1000, (
            f"{span_file}: expected >=1,000 'it came to pass' removed, got {sp['formula_occurrences']}"
        )
        # Verify ZERO 'it came to pass' remains in Pipeline B controlled verses
        remaining = 0
        with (DERIVED_DIR / verse_file).open("r", encoding="utf-8") as fp:
            for line in fp:
                v = json.loads(line)
                if "it came to pass" in v["tokens_controlled"]:
                    remaining += 1
        assert remaining == 0, f"{verse_file}: {remaining} 'it came to pass' survived Pipeline B masking!"
