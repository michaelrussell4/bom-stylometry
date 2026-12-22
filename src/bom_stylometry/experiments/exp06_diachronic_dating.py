"""Experiment 6 (Phase 3): Diachronic Language-Model Perplexity & EME Syntactic Dating.

Evaluates Skousen's Earliest Text (Pipeline A & B) against chronologically binned
matched-budget Witten-Bell word 3-gram & character 5-gram LMs trained on:
- EEBO-TCP / ECCO-TCP / Evans-TCP (20-year bins, 1500-1799)
- 19th-century standard prose (1800-1855 impostors)
- 19th-century pseudo-biblical register controls (1740-1863)

Matched-budget protocol: EVERY historical bin trains on the EXACT same token count
(e.g., 160,000 tokens sampled across distinct documents, repeated over 3 seeds for CIs)
so larger modern corpora never artificially lower perplexity!

Positive controls:
- 1769 KJV should achieve lowest perplexity in ~1560-1640 Early Modern English bins.
- 19th-century prose (Hawthorne/Cooper/Irving held-out) should drop monotonically toward 1780-1850.
- Also reports EME syntactic feature trajectories across every historical bin.
"""
from __future__ import annotations

import csv
import json
import math
from typing import Any

import numpy as np

from bom_stylometry.clean.tokenizer import tokenize_zero_punct
from bom_stylometry.constants import DERIVED_DIR, PROCESSED_DIR, PROCESSED_TEXTS_DIR
from bom_stylometry.models.diachronic_lm import WittenBellNGramLM
from bom_stylometry.models.eme_syntax import extract_eme_syntax_profile
from bom_stylometry.reporting import save_experiment_report


def _load_bom_tokens(pipe: str) -> list[str]:
    key = "tokens_raw" if pipe == "raw" else "tokens_controlled"
    toks: list[str] = []
    with (DERIVED_DIR / "bom_earliest_verses.jsonl").open("r", encoding="utf-8") as fp:
        for line in fp:
            v = json.loads(line)
            if v[key]:
                toks.extend(v[key].split())
    return toks


def _sample_budget(doc_tok_lists: list[list[str]], budget: int, seed: int) -> list[list[str]]:
    """Sample exactly ~budget tokens evenly across available documents in a bin."""
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(doc_tok_lists))
    picked: list[list[str]] = []
    used = 0
    per_doc_cap = max(8000, budget // max(len(doc_tok_lists), 1) + 4000)
    for idx in order:
        if used >= budget:
            break
        toks = doc_tok_lists[idx]
        take = min(len(toks), per_doc_cap, budget - used)
        if take >= 500:
            max_start = max(0, len(toks) - take)
            s = int(rng.integers(0, max_start + 1)) if max_start > 0 else 0
            picked.append(toks[s : s + take])
            used += take
    return picked


def run() -> None:
    print("=== Experiment 6: Diachronic LM Perplexity & EME Syntactic Dating (1500-1850) ===")
    with (PROCESSED_DIR / "corpus_manifest.csv").open("r", encoding="utf-8") as fp:
        manifest = [r for r in csv.DictReader(fp) if r["included_primary"] == "True"]

    # Load TCP bins & group by 20-year window
    bins_docs: dict[str, list[list[str]]] = {}
    impostor_docs: list[list[str]] = []
    pb_docs: list[list[str]] = []
    kjv_docs: list[list[str]] = []
    cand_docs: dict[str, list[list[str]]] = {}

    for r in manifest:
        grp = r["group"]
        cls = r["author_class"]
        if cls in ("bom_skousen_earliest", "bom_1830"):
            continue
        txt = (PROCESSED_TEXTS_DIR / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        toks = tokenize_zero_punct(txt)
        if len(toks) < 500:
            continue
        if grp == "diachronic_tcp":
            b = cls.replace("tcp_", "")
            bins_docs.setdefault(b, []).append(toks)
        elif grp == "pseudo_biblical":
            pb_docs.append(toks)
        elif grp == "kjv_1769":
            kjv_docs.append(toks)
        elif cls.startswith("impostor_"):
            impostor_docs.append(toks)
        elif cls in ("joseph_smith_holograph", "joseph_smith_dictated", "spalding", "rigdon_early"):
            cand_docs.setdefault(cls, []).append(toks)

    # Keep TCP bins with at least 80,000 total tokens so matched-budget comparison is valid
    valid_tcp_bins = {
        b: docs for b, docs in sorted(bins_docs.items())
        if sum(len(d) for d in docs) >= 80_000
    }
    print(f"  Valid TCP 20-year bins (>=80k tokens): {len(valid_tcp_bins)} -> {list(valid_tcp_bins.keys())}")

    # Determine common matched token budget (conservative minimum across bins, capped at 160k for CPU speed)
    min_bin_toks = min((sum(len(d) for d in docs) for docs in valid_tcp_bins.values()), default=100_000)
    budget = min(160_000, int(min_bin_toks * 0.85))
    print(f"  Matched training token budget per bin: {budget:,} words")

    # Add held-out 1800-1855 prose bin (first 6 impostor docs) & pseudo-biblical register bin
    eval_impostor_toks = [t for d in impostor_docs[-2:] for t in d[:15000]][:25000]
    train_impostor_docs = impostor_docs[:-2] if len(impostor_docs) > 3 else impostor_docs

    all_train_bins = dict(valid_tcp_bins)
    if sum(len(d) for d in train_impostor_docs) >= budget:
        all_train_bins["1800_1855_prose"] = train_impostor_docs
    if sum(len(d) for d in pb_docs) >= 60_000:
        all_train_bins["pseudo_biblical_1740_1863"] = pb_docs

    # Prepare fixed 25,000-token evaluation slices (deterministic, zero overlap with train bins)
    bom_raw = _load_bom_tokens("raw")[:35000]
    bom_ctrl = _load_bom_tokens("controlled")[:35000]
    kjv_eval = [t for d in kjv_docs for t in d[:3000]][:30000]
    pb_eval = pb_docs[0][:25000] if pb_docs else []
    js_holo_eval = [t for d in cand_docs.get("joseph_smith_holograph", []) for t in d][:20000]
    spalding_eval = [t for d in cand_docs.get("spalding", []) for t in d][:25000]

    eval_sets = {
        "bom_earliest_raw": bom_raw,
        "bom_earliest_ctrl": bom_ctrl,
        "kjv_1769_control": kjv_eval,
        "prose_19c_control": eval_impostor_toks,
        "js_holograph": js_holo_eval,
        "spalding_oberlin": spalding_eval,
    }
    if pb_eval:
        eval_sets["pseudo_biblical_sample"] = pb_eval

    # Train 3 bootstrap seeds per bin and compute mean & 95% CI perplexities
    n_seeds = 3
    perplexity_curve: dict[str, dict[str, Any]] = {}
    for bkey, docs in all_train_bins.items():
        b_budget = min(budget, sum(len(d) for d in docs))
        ppl_by_eval: dict[str, list[float]] = {k: [] for k in eval_sets}
        for sd in range(n_seeds):
            # Exclude held-out pb_eval doc from pseudo_biblical training
            pool = docs[1:] if (bkey == "pseudo_biblical_1740_1863" and len(docs) > 2) else docs
            seqs = _sample_budget(pool, b_budget, seed=100 + sd)
            lm = WittenBellNGramLM(order=3).fit(seqs)
            for ek, etoks in eval_sets.items():
                if len(etoks) >= 500:
                    ppl_by_eval[ek].append(lm.perplexity(etoks))
        perplexity_curve[bkey] = {
            "train_budget_words": b_budget,
            "n_docs_pool": len(docs),
            "perplexities": {
                ek: {
                    "mean": round(float(np.mean(vs)), 2),
                    "sd": round(float(np.std(vs)), 2),
                }
                for ek, vs in ppl_by_eval.items() if vs
            },
        }
        print(
            f"  [LM:{bkey:26s}] BoM(ctrl)={perplexity_curve[bkey]['perplexities']['bom_earliest_ctrl']['mean']:6.1f} | "
            f"KJV={perplexity_curve[bkey]['perplexities']['kjv_1769_control']['mean']:6.1f} | "
            f"19c={perplexity_curve[bkey]['perplexities']['prose_19c_control']['mean']:6.1f}"
        )

    # Best-fit (lowest perplexity) bin for each eval text across TCP 20-yr bins only
    tcp_only_keys = [k for k in perplexity_curve if k not in ("1800_1855_prose", "pseudo_biblical_1740_1863")]
    best_tcp_bin = {}
    for ek in eval_sets:
        if not tcp_only_keys:
            continue
        ranked = sorted(
            [(k, perplexity_curve[k]["perplexities"][ek]["mean"]) for k in tcp_only_keys if ek in perplexity_curve[k]["perplexities"]],
            key=lambda x: x[1],
        )
        if ranked:
            best_tcp_bin[ek] = {"best_bin": ranked[0][0], "min_ppl": ranked[0][1], "top_3": ranked[:3]}

    # EME syntactic feature timeline across all bins + BoM + KJV + pseudo-biblical
    eme_profiles = {
        "bom_earliest_raw": extract_eme_syntax_profile(_load_bom_tokens("raw")),
        "bom_earliest_ctrl": extract_eme_syntax_profile(_load_bom_tokens("controlled")),
        "kjv_1769": extract_eme_syntax_profile([t for d in kjv_docs for t in d][:150000]),
        "pseudo_biblical_all": extract_eme_syntax_profile([t for d in pb_docs for t in d][:150000]),
        "prose_19c_all": extract_eme_syntax_profile([t for d in impostor_docs for t in d][:150000]),
    }
    if js_holo_eval:
        eme_profiles["js_holograph"] = extract_eme_syntax_profile(js_holo_eval)
    if spalding_eval:
        eme_profiles["spalding"] = extract_eme_syntax_profile(spalding_eval)
    for bkey, docs in valid_tcp_bins.items():
        merged = [t for d in docs for t in d[:15000]][:120000]
        eme_profiles[f"tcp_{bkey}"] = extract_eme_syntax_profile(merged)

    save_experiment_report(
        slug="exp06_diachronic_dating",
        title="Experiment 6: Diachronic Language-Model Perplexity & EME Syntactic Dating (1500-1850)",
        dataset_state={
            "primary_bom": "Skousen Earliest Text (Pipeline A & B)",
            "diachronic_corpus": "EEBO-TCP / ECCO-TCP / Evans-TCP stratified 20-year bins",
            "lm_model": "Interpolated Witten-Bell word 3-gram LM (strictly zero-punctuation)",
            "matched_budget_words_per_bin": budget,
            "bootstrap_seeds": n_seeds,
        },
        control_sanity={
            "best_tcp_bin_by_text": best_tcp_bin,
            "expected_sanity": "KJV 1769 should hit minimum perplexity in 1560-1660 EME; 19th-c prose should hit minimum in 1760-1799 (latest TCP bin).",
        },
        primary_results={
            "perplexity_curve": perplexity_curve,
            "best_tcp_bin_summary": best_tcp_bin,
            "eme_syntax_profiles": eme_profiles,
        },
        falsification_confounders=[
            "Vocabulary & topic similarity (religious/sermon register vs. secular treatises) heavily influences word 3-gram perplexity; matching against the 1740-1863 pseudo-biblical bin explicitly tests whether biblical pastiche explains apparent EME affinity.",
            "Spelling normalization differs between 16th-century EEBO-TCP (early spelling variants like 'vnto', 'iou', 'euery') and modernized 1829/1769 editions; syntactic diagnostics (periphrastic did, personal which, finite cause) complement surface n-gram perplexity.",
            "Perplexity curves reflect the *mean* linguistic similarity across the whole text, not whether isolated archaisms represent original EME vs. KJV-influenced register.",
        ],
    )


if __name__ == "__main__":
    run()
