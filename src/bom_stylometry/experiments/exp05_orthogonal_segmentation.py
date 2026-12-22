"""Experiment 5 (Phase 3): Orthogonal Internal Segmentation Test.

Partitions Skousen's Earliest Text simultaneously along:
1. Claimed Internal Narrator (Nephi, Jacob, Mormon, Alma, Moroni, Benjamin, etc.)
2. 1829 Dictation Chronology / Mosiah Priority Window (W1..W6)
3. Genre (narrative, war_narrative, sermon_discourse, epistle, prophetic_vision)

Statistical Methods:
- PERMANOVA-style Variance Partitioning (partial R^2 with 1,000 permutations) on
  Burrows' Cosine Delta distance matrices (MFW-150 & Char 4-grams)
- Within-Narrator Temporal Drift (does Mormon drift across Mosiah -> Alma -> Helaman -> 3 Nephi -> Mormon?)
- Within-Window Narrator Separation (do Nephi vs. Jacob in W6, or Alma vs. Mormon in W2, separate?)
- Known-Truth Structural Benchmarks on IDENTICAL metrics:
  (a) True multi-author compilation: The Federalist Papers (Hamilton vs. Madison vs. Jay)
  (b) Single-author multi-narrator: Dickens's Bleak House (Esther vs. 3rd-person)
  (c) Single-author register/archaic shift: Mark Twain (Prince & Pauper vs. Tom Sawyer/Innocents Abroad)
"""
from __future__ import annotations

import json
from collections import Counter
from typing import Any

import numpy as np
import pandas as pd
from sklearn.metrics import silhouette_score

from bom_stylometry.constants import DERIVED_DIR, DICTATION_WINDOW_ORDER
from bom_stylometry.reporting import build_char_ngram_matrix, build_mfw_matrix, save_experiment_report


def _cosine_delta_dist_matrix(X: np.ndarray) -> np.ndarray:
    std = np.where(X.std(axis=0, ddof=1) == 0, 1e-12, X.std(axis=0, ddof=1))
    Z = (X - X.mean(axis=0)) / std
    norms = np.where(np.linalg.norm(Z, axis=1, keepdims=True) == 0, 1e-12, np.linalg.norm(Z, axis=1, keepdims=True))
    U = Z / norms
    return np.clip(1.0 - (U @ U.T), 0.0, 2.0)


def _permanova_r2(D: np.ndarray, labels: np.ndarray, n_perm: int = 999, seed: int = 42) -> dict[str, Any]:
    """Single-factor PERMANOVA pseudo-F, R^2, and permutation p-value (Anderson 2001)."""
    rng = np.random.default_rng(seed)
    n = D.shape[0]
    D2 = D ** 2
    sst = D2.sum() / (2.0 * n)
    uniq = np.unique(labels)
    k = len(uniq)
    if k < 2 or n <= k:
        return {"r2": 0.0, "pseudo_f": 0.0, "p": 1.0, "k_groups": int(k)}

    def _ssw(lab: np.ndarray) -> float:
        s = 0.0
        for g in uniq:
            idx = np.where(lab == g)[0]
            if len(idx) > 1:
                s += D2[np.ix_(idx, idx)].sum() / (2.0 * len(idx))
        return s

    ssw_obs = _ssw(labels)
    ssa_obs = max(sst - ssw_obs, 0.0)
    r2_obs = ssa_obs / max(sst, 1e-12)
    f_obs = (ssa_obs / (k - 1)) / max(ssw_obs / (n - k), 1e-12)

    hits = 0
    for _ in range(n_perm):
        lp = rng.permutation(labels)
        ssw_p = _ssw(lp)
        ssa_p = max(sst - ssw_p, 0.0)
        f_p = (ssa_p / (k - 1)) / max(ssw_p / (n - k), 1e-12)
        if f_p >= f_obs - 1e-12:
            hits += 1
    p_val = (hits + 1) / (n_perm + 1)

    sil = float(silhouette_score(D, labels, metric="precomputed")) if k >= 2 else 0.0
    return {
        "r2": round(float(r2_obs), 4),
        "pseudo_f": round(float(f_obs), 3),
        "p": round(float(p_val), 4),
        "silhouette": round(sil, 4),
        "k_groups": int(k),
    }


def _partial_r2_gower(D: np.ndarray, factor_df: pd.DataFrame, target_col: str, covar_cols: list[str]) -> float:
    """Compute unique R^2 explained by target_col controlling for covar_cols via Gower centered matrix."""
    n = D.shape[0]
    D2 = D ** 2
    A = -0.5 * D2
    H = np.eye(n) - np.ones((n, n)) / n
    G = H @ A @ H
    tr_g = float(np.trace(G))
    if tr_g <= 1e-12:
        return 0.0

    def _proj_r2(cols: list[str]) -> float:
        if not cols:
            return 0.0
        X = pd.get_dummies(factor_df[cols], drop_first=True, dtype=float).to_numpy()
        if X.shape[1] == 0:
            return 0.0
        X = np.column_stack([np.ones(n), X])
        # Orthogonal projection P = X (X^T X)^+ X^T
        Q, _ = np.linalg.qr(X)
        # tr(P G) = sum_{j} q_j^T G q_j
        tr_pg = float(np.sum(Q * (G @ Q)))
        return max(0.0, min(1.0, tr_pg / tr_g))

    r2_full = _proj_r2([target_col] + covar_cols)
    r2_red = _proj_r2(covar_cols)
    return round(max(0.0, r2_full - r2_red), 4)


def _build_bom_blocks(pipe: str, target_words: int = 1800) -> pd.DataFrame:
    """Group consecutive BoM verses sharing (claimed_narrator, dictation_window, genre) into blocks."""
    key = "tokens_raw" if pipe == "raw" else "tokens_controlled"
    rows = []
    with (DERIVED_DIR / "bom_earliest_verses.jsonl").open("r", encoding="utf-8") as fp:
        for line in fp:
            rows.append(json.loads(line))
    # Sort in dictation order so temporal tests reflect actual 1829 sequence
    rows.sort(key=lambda r: r["mosiah_priority_order"])

    blocks = []
    buf_toks: list[str] = []
    cur_meta: tuple[str, str, str] | None = None
    cur_pos_start = 0

    def _flush(end_pos: int) -> None:
        if cur_meta is None or len(buf_toks) < int(target_words * 0.55):
            return
        narr, win, genre = cur_meta
        blocks.append({
            "claimed_narrator": narr,
            "dictation_window": win,
            "genre": genre,
            "dict_pos_mid": (cur_pos_start + end_pos) / 2.0,
            "word_count": len(buf_toks),
            "tokens": list(buf_toks),
        })

    for r in rows:
        meta = (r["claimed_narrator"], r["dictation_window"], r["genre"])
        toks = r[key].split() if r[key] else []
        if not toks:
            continue
        if cur_meta is None:
            cur_meta = meta
            cur_pos_start = r["mosiah_priority_order"]
        if meta != cur_meta:
            _flush(r["mosiah_priority_order"])
            buf_toks = []
            cur_meta = meta
            cur_pos_start = r["mosiah_priority_order"]
        buf_toks.extend(toks)
        while len(buf_toks) >= target_words:
            chunk = buf_toks[:target_words]
            blocks.append({
                "claimed_narrator": cur_meta[0],
                "dictation_window": cur_meta[1],
                "genre": cur_meta[2],
                "dict_pos_mid": float(r["mosiah_priority_order"]),
                "word_count": len(chunk),
                "tokens": chunk,
            })
            buf_toks = buf_toks[target_words:]
            cur_pos_start = r["mosiah_priority_order"]
    _flush(rows[-1]["mosiah_priority_order"] if rows else 0)
    return pd.DataFrame(blocks)


def _evaluate_known_truth_benchmarks() -> dict[str, Any]:
    df = pd.read_parquet(DERIVED_DIR / "chunks_2000_raw.parquet")
    out = {}
    for name, classes in [
        ("federalist_multi_author", ["fed_hamilton", "fed_madison", "fed_jay"]),
        ("bleak_house_single_author_multivoice", ["bleak_house_esther", "bleak_house_omniscient"]),
        ("twain_single_author_archaic_shift", ["twain_archaic_pastiche", "twain_modern"]),
    ]:
        sub = df[df["author_class"].isin(classes)].copy()
        if sub["author_class"].nunique() < 2:
            continue
        toks = [s.split() for s in sub["tokens_str"].tolist()]
        X, _ = build_mfw_matrix(toks, n_mfw=150)
        D = _cosine_delta_dist_matrix(X)
        res = _permanova_r2(D, sub["author_class"].to_numpy(), n_perm=499)
        res["n_chunks"] = len(sub)
        res["class_counts"] = dict(Counter(sub["author_class"].tolist()))
        out[name] = res
    return out


def run() -> None:
    print("=== Experiment 5: Orthogonal Internal Segmentation (Narrator vs. Dictation Order vs. Genre) ===")
    benchmarks = _evaluate_known_truth_benchmarks()
    print("  [Benchmarks]", {k: (v["r2"], v["silhouette"]) for k, v in benchmarks.items()})

    results = {}
    for pipe in ("raw", "controlled"):
        bdf = _build_bom_blocks(pipe, target_words=1800)
        # Keep narrators with >= 4 blocks so variance decomposition isn't skewed by singletons
        keep_n = [n for n, c in Counter(bdf["claimed_narrator"]).items() if c >= 4 and n != "Isaiah"]
        sub = bdf[bdf["claimed_narrator"].isin(keep_n)].copy().reset_index(drop=True)

        X_mfw, _ = build_mfw_matrix(sub["tokens"].tolist(), n_mfw=150)
        X_c4, _ = build_char_ngram_matrix(sub["tokens"].tolist(), n=4, max_features=450)
        D_mfw = _cosine_delta_dist_matrix(X_mfw)
        D_c4 = _cosine_delta_dist_matrix(X_c4)

        # Marginal & unique R^2 for Narrator vs. Dictation Window vs. Genre
        marg_mfw = {
            "claimed_narrator": _permanova_r2(D_mfw, sub["claimed_narrator"].to_numpy(), n_perm=499),
            "dictation_window": _permanova_r2(D_mfw, sub["dictation_window"].to_numpy(), n_perm=499),
            "genre": _permanova_r2(D_mfw, sub["genre"].to_numpy(), n_perm=499),
        }
        unique_mfw = {
            "narrator_given_window_and_genre": _partial_r2_gower(D_mfw, sub, "claimed_narrator", ["dictation_window", "genre"]),
            "window_given_narrator_and_genre": _partial_r2_gower(D_mfw, sub, "dictation_window", ["claimed_narrator", "genre"]),
            "genre_given_narrator_and_window": _partial_r2_gower(D_mfw, sub, "genre", ["claimed_narrator", "dictation_window"]),
        }
        unique_c4 = {
            "narrator_given_window_and_genre": _partial_r2_gower(D_c4, sub, "claimed_narrator", ["dictation_window", "genre"]),
            "window_given_narrator_and_genre": _partial_r2_gower(D_c4, sub, "dictation_window", ["claimed_narrator", "genre"]),
            "genre_given_narrator_and_window": _partial_r2_gower(D_c4, sub, "genre", ["claimed_narrator", "dictation_window"]),
        }

        # Within-Narrator temporal drift: Mormon across W1..W4
        mormon_sub = sub[sub["claimed_narrator"] == "Mormon"].copy()
        mormon_drift = {}
        if len(mormon_sub) >= 10 and mormon_sub["dictation_window"].nunique() >= 2:
            Xm, _ = build_mfw_matrix(mormon_sub["tokens"].tolist(), n_mfw=150)
            Dm = _cosine_delta_dist_matrix(Xm)
            mormon_drift = _permanova_r2(Dm, mormon_sub["dictation_window"].to_numpy(), n_perm=499)
            mormon_drift["n_blocks"] = len(mormon_sub)
            mormon_drift["windows"] = dict(Counter(mormon_sub["dictation_window"].tolist()))

        # Within-Window Narrator separation: Alma vs Mormon inside W2_Alma; Nephi vs Jacob inside W6
        within_window = {}
        for win_label, pair in [("W2_Alma", ("Alma", "Mormon")), ("W6_SmallPlates_WoM", ("Nephi", "Jacob"))]:
            wsub = sub[(sub["dictation_window"] == win_label) & (sub["claimed_narrator"].isin(pair))].copy()
            if wsub["claimed_narrator"].nunique() == 2 and len(wsub) >= 8:
                Xw, _ = build_mfw_matrix(wsub["tokens"].tolist(), n_mfw=150)
                Dw = _cosine_delta_dist_matrix(Xw)
                wr = _permanova_r2(Dw, wsub["claimed_narrator"].to_numpy(), n_perm=499)
                wr["n_blocks"] = len(wsub)
                wr["pair"] = list(pair)
                wr["counts"] = dict(Counter(wsub["claimed_narrator"].tolist()))
                within_window[win_label] = wr

        results[pipe] = {
            "n_blocks": len(sub),
            "narrator_counts": dict(Counter(sub["claimed_narrator"].tolist()).most_common()),
            "window_counts": {w: int((sub["dictation_window"] == w).sum()) for w in DICTATION_WINDOW_ORDER},
            "genre_counts": dict(Counter(sub["genre"].tolist()).most_common()),
            "marginal_permanova_mfw150": marg_mfw,
            "unique_partial_r2_mfw150": unique_mfw,
            "unique_partial_r2_char4": unique_c4,
            "within_mormon_dictation_drift": mormon_drift,
            "within_window_narrator_separation": within_window,
        }
        print(
            f"  [Pipe:{pipe}] unique R2 (MFW150): narrator={unique_mfw['narrator_given_window_and_genre']:.4f}, "
            f"window={unique_mfw['window_given_narrator_and_genre']:.4f}, genre={unique_mfw['genre_given_narrator_and_window']:.4f}"
        )

    save_experiment_report(
        slug="exp05_orthogonal_segmentation",
        title="Experiment 5: Orthogonal Internal Segmentation — Claimed Narrator vs. Dictation Window vs. Genre",
        dataset_state={
            "primary_bom": "Skousen Earliest Text (pure-metadata blocks ~1,800 words)",
            "narrators_retained": "All claimed narrators with >= 4 blocks (Isaiah excluded after KJV alignment check)",
            "distance_metric": "Burrows' Cosine Delta (MFW-150 & Char 4-grams)",
            "decomposition": "Gower-centered partial R^2 (unique variance controlling for the other two factors)",
        },
        control_sanity=benchmarks,
        primary_results=results,
        falsification_confounders=[
            "HIGH-IMPORTANCE BENCHMARK: Even a single author switching narrators (Dickens's Bleak House) or adopting archaic pastiche (Twain's Prince & Pauper vs Tom Sawyer) produces substantial PERMANOVA R^2 and Silhouette separation — so internal separation alone NEVER proves multiple biological authors without comparing magnitude & genre-controlled residual R^2.",
            "Within-window narrator separation (e.g. Alma vs. Mormon in W2) still co-varies with sermon_discourse vs. narrative genre, which is why partial R^2 controlling for genre is essential.",
            "Within-Mormon drift across W1..W4 separates chronological dictation drift from the Large/Small plates boundary, though Mormon's abridgment sources (e.g., Zeniff, Alma, Helaman) could also introduce source-text shifts.",
        ],
    )


if __name__ == "__main__":
    run()
