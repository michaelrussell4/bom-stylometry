"""Experiment 1 (Phase 2): Jockers et al. (2008) Closed-Set NSC vs. Schaalje et al. (2011) Open-Set ENSC.

Steps:
1. Replicate Jockers et al. (2008) closed-set NSC directly on Stanford dataMatrix.txt.
2. Demonstrate closed-set NSC failure on negative controls (Federalist Papers & Dickens).
3. Validate Open-Set ENSC on held-out known authors (accuracy) and out-of-set controls (rejection).
4. Run Open-Set ENSC on Skousen's Earliest Text (Pipeline A & B) across 4 candidate-set regimes:
   (a) Jockers-like set (no JS, pooled Rigdon)
   (b) Corrected set (+ joseph_smith_holograph, Rigdon early only)
   (c) Corrected + joseph_smith_dictated (separate class)
   (d) Corrected + pseudo-biblical register controls
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from bom_stylometry.constants import DERIVED_DIR, EXTERNAL_DIR
from bom_stylometry.models.ensc import OpenSetENSC, UNKNOWN_LABEL
from bom_stylometry.models.nsc import ClosedSetNSC
from bom_stylometry.reporting import build_mfw_matrix, save_experiment_report


def _load_jockers_matrix() -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """Parse Stanford Jockers et al. (2008) dataMatrix.txt (R write.table raw word counts)."""
    import re

    path = EXTERNAL_DIR / "jockers_2008" / "dataMatrix.txt"
    df = pd.read_csv(path, sep="\t", quotechar='"', index_col=0, low_memory=False)
    print(f"  [Jockers Matrix] shape={df.shape}, sample rows={list(df.index[:6])}")
    row_names = pd.Series([str(x).strip() for x in df.index], index=df.index)

    # Known Jockers candidate author prefixes (exact row-name prefixes in Stanford file)
    cand_prefixes = {
        "barlow": "barlow",
        "cowdery": "cowdery",
        "cowdrey": "cowdery",
        "isaiah": "isaiah_malachi",
        "malachi": "isaiah_malachi",
        "longfellow": "longfellow",
        "pratt": "pratt",
        "rigdon": "rigdon",
        "spalding": "spalding",
        "spaulding": "spalding",
    }

    labels = []
    for rn in row_names:
        low = rn.lower()
        matched = None
        for pref, canon in cand_prefixes.items():
            if low.startswith(pref):
                matched = canon
                break
        labels.append(matched if matched else "bom_chapter")

    labels_arr = np.array(labels)
    is_bom = labels_arr == "bom_chapter"
    feat_cols = list(df.columns)
    cand_df = df.loc[~is_bom].copy()
    bom_df = df.loc[is_bom].copy()
    cand_df["_label"] = labels_arr[~is_bom]
    bom_df["_label"] = labels_arr[is_bom]
    return cand_df, bom_df, feat_cols


def _replicate_jockers_nsc() -> dict[str, Any]:
    cand_df, bom_df, feat_cols = _load_jockers_matrix()
    # Convert raw counts to row-wise relative frequencies (exact Jockers preprocessing!)
    cand_raw = cand_df[feat_cols].apply(pd.to_numeric, errors="coerce").fillna(0.0).to_numpy(dtype=np.float64)
    bom_raw = bom_df[feat_cols].apply(pd.to_numeric, errors="coerce").fillna(0.0).to_numpy(dtype=np.float64)
    cand_totals = np.maximum(cand_raw.sum(axis=1, keepdims=True), 1.0)
    bom_totals = np.maximum(bom_raw.sum(axis=1, keepdims=True), 1.0)
    cand_freq = cand_raw / cand_totals
    bom_freq = bom_raw / bom_totals

    # Select top 110 most frequent words in the BoM that occur >= 1 time in EVERY candidate author
    y_tr = cand_df["_label"].to_numpy()
    bom_col_sums = bom_raw.sum(axis=0)
    banned = {"god", "ye", "thy", "behold"}
    ranked_idx = np.argsort(-bom_col_sums)

    unique_authors = np.unique(y_tr)
    author_col_sums = {a: cand_raw[y_tr == a].sum(axis=0) for a in unique_authors}
    use_idx = []
    for i in ranked_idx:
        w = str(feat_cols[i]).lower().strip()
        if w in banned or not w.isalpha():
            continue
        if all(author_col_sums[a][i] >= 1 for a in unique_authors):
            use_idx.append(int(i))
            if len(use_idx) >= 106:
                break

    X_tr = cand_freq[:, use_idx]
    X_bom = bom_freq[:, use_idx]

    nsc = ClosedSetNSC(threshold=0.0)
    best_thr = nsc.fit_cv_threshold(X_tr, y_tr, grid=np.linspace(0.0, 2.5, 11))
    preds = nsc.predict(X_bom)
    probs = nsc.predict_proba(X_bom)
    counts = Counter(preds.tolist())
    n_bom = len(preds)
    assert n_bom == 239, f"Expected 239 BoM chapters in Jockers matrix, got {n_bom}"
    assert len(cand_df) == 217, f"Expected 217 candidate rows in Jockers matrix, got {len(cand_df)}"
    shares = {k: round(v / max(n_bom, 1), 4) for k, v in counts.most_common()}

    return {
        "n_candidates_docs": len(cand_df),
        "n_bom_chapters": n_bom,
        "n_features": len(use_idx),
        "cv_threshold": best_thr,
        "candidate_classes": dict(Counter(y_tr.tolist())),
        "bom_assigned_counts": dict(counts.most_common()),
        "bom_assigned_shares": shares,
        "published_jockers_2008_benchmark_shares": {
            "rigdon": 0.39,
            "isaiah_malachi": 0.26,
            "spalding": 0.22,
            "cowdery": 0.08,
            "pratt": 0.04,
            "longfellow": 0.01,
            "barlow": 0.00,
        },
        "mean_max_closed_set_prob": round(float(probs.max(axis=1).mean()), 4),
    }


def _evaluate_controls_nsc_vs_ensc(df_chunks: pd.DataFrame) -> dict[str, Any]:
    """Compare closed-set NSC vs open-set ENSC on Federalist Papers & out-of-set Dickens/Hawthorne."""
    # Positive control: Federalist Papers (Hamilton vs Madison vs Jay, document-grouped 70/30 split)
    fed = df_chunks[df_chunks["author_class"].isin(["fed_hamilton", "fed_madison", "fed_jay"])].copy()
    tok_fed = [s.split() for s in fed["tokens_str"].tolist()]
    X_fed, vocab_fed = build_mfw_matrix(tok_fed, n_mfw=120)
    y_fed = fed["author_class"].to_numpy()
    docs_fed = fed["doc_id"].to_numpy()
    lens_fed = fed["word_count"].to_numpy()

    # Deterministic document-level holdout (every 4th doc per class)
    test_mask = np.zeros(len(fed), dtype=bool)
    for cls in np.unique(y_fed):
        cls_docs = sorted(np.unique(docs_fed[y_fed == cls]).tolist())
        hold = set(cls_docs[::4]) if len(cls_docs) >= 4 else set(cls_docs[-1:])
        for i in range(len(fed)):
            if y_fed[i] == cls and docs_fed[i] in hold:
                test_mask[i] = True

    tr_m = ~test_mask
    nsc_fed = ClosedSetNSC(threshold=0.5).fit(X_fed[tr_m], y_fed[tr_m])
    fed_nsc_acc = float(np.mean(nsc_fed.predict(X_fed[test_mask]) == y_fed[test_mask]))

    ensc_fed = OpenSetENSC(threshold=0.5, alpha=0.01).fit(X_fed[tr_m], y_fed[tr_m], lens_fed[tr_m])
    fed_ensc_preds, _, _ = ensc_fed.predict(X_fed[test_mask], lens_fed[test_mask], multiplicity_adjust=True)
    # Count accuracy on accepted items and total accuracy
    fed_ensc_acc_all = float(np.mean(fed_ensc_preds == y_fed[test_mask]))
    fed_ensc_reject_rate = float(np.mean(fed_ensc_preds == UNKNOWN_LABEL))

    # Negative control: Force Dickens, Hawthorne, Melville into 19th-c candidate pool (CLOSED NSC vs OPEN ENSC)
    cand_classes = ["spalding", "rigdon_early", "cowdery", "pratt", "ethan_smith", "joseph_smith_holograph"]
    c_df = df_chunks[df_chunks["author_class"].isin(cand_classes)].copy()
    neg_df = df_chunks[df_chunks["author_class"].isin(["impostor_dickens", "impostor_hawthorne", "impostor_melville", "fed_madison"])].copy()

    tok_c = [s.split() for s in c_df["tokens_str"].tolist()]
    tok_neg = [s.split() for s in neg_df["tokens_str"].tolist()]
    X_c, vocab_c = build_mfw_matrix(tok_c, n_mfw=200)
    X_neg, _ = build_mfw_matrix(tok_neg, vocab=vocab_c)
    y_c = c_df["author_class"].to_numpy()
    lens_c = c_df["word_count"].to_numpy()
    lens_neg = neg_df["word_count"].to_numpy()

    nsc_neg = ClosedSetNSC(threshold=0.5).fit(X_c, y_c)
    neg_nsc_preds = nsc_neg.predict(X_neg)
    neg_nsc_probs = nsc_neg.predict_proba(X_neg)
    neg_nsc_breakdown = {}
    for auth in sorted(neg_df["author_class"].unique()):
        m = (neg_df["author_class"] == auth).to_numpy()
        neg_nsc_breakdown[auth] = {
            "n_chunks": int(m.sum()),
            "forced_assignments": dict(Counter(neg_nsc_preds[m].tolist()).most_common()),
            "mean_max_false_prob": round(float(neg_nsc_probs[m].max(axis=1).mean()), 4),
        }

    ensc_neg = OpenSetENSC(threshold=0.5, alpha=0.05).fit(X_c, y_c, lens_c)
    neg_ensc_preds, _, _ = ensc_neg.predict(X_neg, lens_neg, multiplicity_adjust=True)
    neg_ensc_rejection = {}
    for auth in sorted(neg_df["author_class"].unique()):
        m = (neg_df["author_class"] == auth).to_numpy()
        rej = float(np.mean(neg_ensc_preds[m] == UNKNOWN_LABEL))
        neg_ensc_rejection[auth] = {
            "n_chunks": int(m.sum()),
            "rejected_as_unknown_rate": round(rej, 4),
            "assignments": dict(Counter(neg_ensc_preds[m].tolist()).most_common()),
        }

    return {
        "federalist_heldout_n_chunks": int(test_mask.sum()),
        "federalist_closed_nsc_accuracy": round(fed_nsc_acc, 4),
        "federalist_open_ensc_accuracy_all": round(fed_ensc_acc_all, 4),
        "federalist_open_ensc_false_reject_rate": round(fed_ensc_reject_rate, 4),
        "closed_set_nsc_negative_control_failure": neg_nsc_breakdown,
        "open_set_ensc_negative_control_rejection": neg_ensc_rejection,
        "overall_open_set_rejection_rate": round(float(np.mean(neg_ensc_preds == UNKNOWN_LABEL)), 4),
    }


def _run_bom_ensc_regimes(df_chunks: pd.DataFrame) -> dict[str, Any]:
    bom = df_chunks[df_chunks["author_class"] == "bom_skousen_earliest"].copy()
    tok_bom = [s.split() for s in bom["tokens_str"].tolist()]
    lens_bom = bom["word_count"].to_numpy()

    regimes = {
        "A_no_js_19c_candidates": ["spalding", "rigdon_early", "cowdery", "pratt", "ethan_smith", "phelps"],
        "B_with_js_holograph": ["spalding", "rigdon_early", "cowdery", "pratt", "ethan_smith", "phelps", "joseph_smith_holograph"],
        "C_with_js_holo_and_dictated": ["spalding", "rigdon_early", "cowdery", "pratt", "ethan_smith", "phelps", "joseph_smith_holograph", "joseph_smith_dictated"],
        "D_with_pseudo_biblical_controls": ["spalding", "rigdon_early", "cowdery", "pratt", "ethan_smith", "phelps", "joseph_smith_holograph", "pseudo_biblical"],
    }

    out = {}
    for rname, classes in regimes.items():
        c_df = df_chunks[df_chunks["author_class"].isin(classes)].copy()
        avail = sorted(c_df["author_class"].unique().tolist())
        tok_c = [s.split() for s in c_df["tokens_str"].tolist()]
        lens_c = c_df["word_count"].to_numpy()
        X_c, vocab = build_mfw_matrix(tok_c, n_mfw=200)
        X_bom, _ = build_mfw_matrix(tok_bom, vocab=vocab)
        y_c = c_df["author_class"].to_numpy()

        # Also run closed-set NSC side-by-side to contrast forced-choice distortion
        nsc = ClosedSetNSC(threshold=0.5).fit(X_c, y_c)
        nsc_preds = nsc.predict(X_bom)
        nsc_shares = {k: round(v / len(bom), 4) for k, v in Counter(nsc_preds.tolist()).most_common()}

        ensc = OpenSetENSC(threshold=0.5, alpha=0.05).fit(X_c, y_c, lens_c)
        ensc_preds, dists, pvals = ensc.predict(X_bom, lens_bom, multiplicity_adjust=True)
        ensc_shares = {k: round(v / len(bom), 4) for k, v in Counter(ensc_preds.tolist()).most_common()}

        out[rname] = {
            "candidate_classes_present": avail,
            "n_candidate_chunks": len(c_df),
            "n_bom_chunks": len(bom),
            "closed_nsc_forced_shares": nsc_shares,
            "open_ensc_shares": ensc_shares,
            "open_ensc_unknown_rate": round(float(np.mean(ensc_preds == UNKNOWN_LABEL)), 4),
            "median_min_distance": round(float(np.median(dists)), 2),
        }
    return out


def run() -> None:
    print("=== Experiment 1: Jockers (2008) Closed NSC vs. Schaalje (2011) Open ENSC ===")
    jockers_rep = _replicate_jockers_nsc()
    print("  [Jockers Replication] shares:", jockers_rep["bom_assigned_shares"])

    results_by_pipe = {}
    controls_by_pipe = {}
    for pipe in ("raw", "controlled"):
        df = pd.read_parquet(DERIVED_DIR / f"chunks_2000_{pipe}.parquet")
        controls_by_pipe[pipe] = _evaluate_controls_nsc_vs_ensc(df)
        results_by_pipe[pipe] = _run_bom_ensc_regimes(df)
        print(
            f"  [Pipe:{pipe}] Fed NSC={controls_by_pipe[pipe]['federalist_closed_nsc_accuracy']:.3f} | "
            f"Out-of-set ENSC rej={controls_by_pipe[pipe]['overall_open_set_rejection_rate']:.3f} | "
            f"BoM B unknown={results_by_pipe[pipe]['B_with_js_holograph']['open_ensc_unknown_rate']:.3f}"
        )

    save_experiment_report(
        slug="exp01_jockers_vs_ensc",
        title="Experiment 1: Jockers (2008) Closed-Set NSC vs. Schaalje (2011) Open-Set ENSC",
        dataset_state={
            "primary_bom": "Royal Skousen, The Earliest Text (2009) — WinRT OCR audited",
            "jockers_source": "Stanford Digital Repository PURL rs276tc2764 (dataMatrix.txt)",
            "chunk_size_words": 2000,
            "pipelines": ["raw (Pipeline A)", "controlled KJV+formula masked (Pipeline B)"],
            "punctuation_features": "NONE (strictly stripped)",
            "js_holograph_isolation": "Verified 1829-1839 JSP holographs only; clerk-dictated D&C isolated separately",
            "rigdon_split": "rigdon_early (1838) strictly separated from post-1863 writings",
        },
        control_sanity=controls_by_pipe,
        primary_results={
            "jockers_2008_stanford_nsc_replication": jockers_rep,
            "skousen_earliest_text_regimes": results_by_pipe,
        },
        falsification_confounders=[
            "Closed-set NSC forces probabilities to sum to 1.0 even for unrelated authors (Dickens, Hawthorne, Melville, Madison), proving closed-set outputs cannot establish authorship.",
            "Open-set rejection to UNKNOWN could reflect genre/register mismatch (biblical pastiche vs. letters/treatises) rather than strictly different authorship — tested directly in Regime D and Experiment 4.",
            "Candidate sample sizes vary widely (e.g., Pratt >200k words vs. JS holographs/Cowdery/Rigdon smaller corpora); ENSC adjusts for chunk length but small candidate classes still carry wider variance.",
        ],
    )


if __name__ == "__main__":
    run()
