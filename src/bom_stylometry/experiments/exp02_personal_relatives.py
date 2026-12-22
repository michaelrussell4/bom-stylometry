"""Experiment 2 (Phase 2): Personal Relative Pronoun Chi-Square Benchmark (Carmack 2021).

Compares personal relative pronouns (who/whom/whose vs. which vs. that) after human
antecedents across:
- Skousen's Earliest Text (Pipeline A & B)
- 1830 First Edition BoM (Pipeline A & B)
- 1769 Blayney KJV
- joseph_smith_holograph vs. joseph_smith_dictated
- Pseudo-biblical register controls (Late War, American Revolution, First Book of Napoleon, etc.)
- 19th-century candidates & prose impostors
- Diachronic EEBO/ECCO/Evans-TCP period bins (1500-1800)

Exports a 100-example stratified audit table so regex precision is directly auditable.
"""
from __future__ import annotations

import csv
import json
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

from bom_stylometry.clean.tokenizer import tokenize_zero_punct
from bom_stylometry.constants import DERIVED_DIR, PROCESSED_DIR, PROCESSED_TEXTS_DIR
from bom_stylometry.models.eme_syntax import extract_personal_relatives
from bom_stylometry.reporting import save_experiment_report


def _cramers_v(table: np.ndarray) -> float:
    if table.sum() == 0 or min(table.shape) < 2:
        return 0.0
    chi2, _, _, _ = stats.chi2_contingency(table)
    n = table.sum()
    r, k = table.shape
    return float(np.sqrt(chi2 / (n * min(r - 1, k - 1))))


def _load_bom_tokens(verse_file: str, pipe: str) -> list[str]:
    key = "tokens_raw" if pipe == "raw" else "tokens_controlled"
    toks: list[str] = []
    with (DERIVED_DIR / verse_file).open("r", encoding="utf-8") as fp:
        for line in fp:
            v = json.loads(line)
            if v[key]:
                toks.extend(v[key].split())
    return toks


def run() -> None:
    print("=== Experiment 2: Personal Relative Pronouns (Carmack 2021 Benchmark) ===")
    with (PROCESSED_DIR / "corpus_manifest.csv").open("r", encoding="utf-8") as fp:
        manifest = [r for r in csv.DictReader(fp) if r["included_primary"] == "True"]

    groups: dict[str, dict[str, int]] = {}
    strict_groups: dict[str, dict[str, int]] = {}
    audit_examples: list[dict[str, str]] = []

    def _accum(label: str, toks: list[str], doc_id: str, grab_ex: int = 0) -> None:
        res_b = extract_personal_relatives(toks, strict=False, collect_examples=grab_ex, doc_id=doc_id)
        res_s = extract_personal_relatives(toks, strict=True)
        g = groups.setdefault(label, {"who_whom_whose": 0, "which": 0, "that": 0, "words": 0})
        gs = strict_groups.setdefault(label, {"who_whom_whose": 0, "which": 0, "that": 0, "words": 0})
        for k in ("who_whom_whose", "which", "that"):
            g[k] += res_b["counts"][k]
            gs[k] += res_s["counts"][k]
        g["words"] += len(toks)
        gs["words"] += len(toks)
        if grab_ex:
            audit_examples.extend(res_b["examples"])

    # Primary & sensitivity BoM (both pipelines)
    _accum("bom_earliest_raw", _load_bom_tokens("bom_earliest_verses.jsonl", "raw"), "skousen_earliest_raw", grab_ex=25)
    _accum("bom_earliest_ctrl", _load_bom_tokens("bom_earliest_verses.jsonl", "controlled"), "skousen_earliest_ctrl", grab_ex=15)
    _accum("bom_1830_raw", _load_bom_tokens("bom_1830_verses.jsonl", "raw"), "bom_1830_raw")
    _accum("bom_1830_ctrl", _load_bom_tokens("bom_1830_verses.jsonl", "controlled"), "bom_1830_ctrl")

    # All other corpora from manifest
    for r in manifest:
        cls = r["author_class"]
        if cls in ("bom_skousen_earliest", "bom_1830"):
            continue
        grp = r["group"]
        txt = (PROCESSED_TEXTS_DIR / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        toks = tokenize_zero_punct(txt)
        if grp == "diachronic_tcp":
            yr = int(r["year"])
            bstart = (yr // 50) * 50
            label = f"tcp_{bstart}_{bstart+49}"
            grab = 5 if len(audit_examples) < 90 and bstart in (1550, 1600, 1750) else 0
        elif grp == "pseudo_biblical":
            label = "pseudo_biblical_all"
            grab = 5 if len(audit_examples) < 80 else 0
        elif cls.startswith("impostor_"):
            label = "impostors_19c_prose"
            grab = 5 if len(audit_examples) < 95 else 0
        elif cls.startswith("fed_"):
            label = "control_federalist_1788"
            grab = 0
        else:
            label = cls
            grab = 5 if cls in ("joseph_smith_holograph", "kjv_1769") and len(audit_examples) < 70 else 0
        _accum(label, toks, r["doc_id"], grab_ex=grab)

    # Summarize table + pairwise chi-square vs bom_earliest_ctrl
    def _summarize(dct: dict[str, dict[str, int]]) -> dict[str, Any]:
        out = {}
        ref = dct["bom_earliest_ctrl"]
        ref_vec = np.array([ref["who_whom_whose"], ref["which"], ref["that"]], dtype=np.float64)
        for lbl, c in sorted(dct.items()):
            tot = c["who_whom_whose"] + c["which"] + c["that"]
            vec = np.array([c["who_whom_whose"], c["which"], c["that"]], dtype=np.float64)
            chi2_p, cv = None, None
            if lbl != "bom_earliest_ctrl" and tot >= 10 and ref_vec.sum() >= 10:
                tbl = np.vstack([ref_vec, vec])
                chi2, p, _, _ = stats.chi2_contingency(tbl)
                chi2_p = {"chi2": round(float(chi2), 2), "p": float(p), "cramers_v": round(_cramers_v(tbl), 4)}
            out[lbl] = {
                "words": c["words"],
                "who_whom_whose": c["who_whom_whose"],
                "which": c["which"],
                "that": c["that"],
                "total": tot,
                "who_pct": round(100 * c["who_whom_whose"] / tot, 2) if tot else 0.0,
                "which_pct": round(100 * c["which"] / tot, 2) if tot else 0.0,
                "that_pct": round(100 * c["that"] / tot, 2) if tot else 0.0,
                "vs_bom_ctrl": chi2_p,
            }
        return out

    broad_sum = _summarize(groups)
    strict_sum = _summarize(strict_groups)

    print(
        f"  BoM Earliest (ctrl): which={broad_sum['bom_earliest_ctrl']['which_pct']:.1f}% | "
        f"KJV={broad_sum.get('kjv_1769', {}).get('which_pct', 0):.1f}% | "
        f"Pseudo-Bib={broad_sum.get('pseudo_biblical_all', {}).get('which_pct', 0):.1f}% | "
        f"JS Holo={broad_sum.get('joseph_smith_holograph', {}).get('which_pct', 0):.1f}% | "
        f"19c Prose={broad_sum.get('impostors_19c_prose', {}).get('which_pct', 0):.1f}%"
    )

    save_experiment_report(
        slug="exp02_personal_relatives",
        title="Experiment 2: Personal Relative Pronouns (Carmack 2021 Chi-Square Benchmark)",
        dataset_state={
            "primary_bom": "Skousen Earliest Text (Pipeline A raw & Pipeline B KJV+formula masked)",
            "sensitivity_bom": "1830 First Edition (Pipeline A & B)",
            "rule_zero_punct": "Strictly zero-punctuation token-pattern extraction (head noun at i-1)",
            "lexicons": "Both broad personal antecedents & strict human-only antecedents evaluated",
        },
        control_sanity={
            "expected_diachronic_direction": "Personal 'which' should be highest in 1500-1650 EEBO & 1769 KJV and sharply lower in 1750-1850 prose.",
            "tcp_1500_1549_which_pct": broad_sum.get("tcp_1500_1549", {}).get("which_pct"),
            "tcp_1600_1649_which_pct": broad_sum.get("tcp_1600_1649", {}).get("which_pct"),
            "tcp_1750_1799_which_pct": broad_sum.get("tcp_1750_1799", {}).get("which_pct"),
            "kjv_1769_which_pct": broad_sum.get("kjv_1769", {}).get("which_pct"),
            "impostors_19c_which_pct": broad_sum.get("impostors_19c_prose", {}).get("which_pct"),
            "audit_examples_saved": len(audit_examples[:100]),
        },
        primary_results={
            "broad_antecedents": broad_sum,
            "strict_antecedents": strict_sum,
        },
        falsification_confounders=[
            "Zero-punctuation lexical pattern matching at position (i-1) misses intervening modifiers/prepositional phrases and can occasionally misclassify non-restrictive or complementizer 'that' — mitigated via strict antecedent sensitivity check and 100-row auditable example sample.",
            "High personal 'which' in the Book of Mormon could reflect authentic Early Modern English syntax, deliberate KJV/biblical imitation beyond our pseudo-biblical controls, or dialectal retention.",
            "Comparing Skousen's Earliest Text vs. 1830 First Edition shows whether Joseph Smith / Oliver Cowdery / John Gilbert edited personal 'which' toward 'who' in 1830.",
        ],
        extra={"audit_examples_sample": audit_examples[:100]},
    )


if __name__ == "__main__":
    run()
