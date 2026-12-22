"""Experiment 7 (Phase 4): Adversarial Self-Audit & Sensitivity Suite.

Actively attempts to break every headline finding from Phases 2 & 3:
1. Chunk-size sensitivity (1,000 vs. 2,000 vs. 5,000 words) for Cosine Delta rankings.
2. Feature-family concordance (MFW 50 / 100 / 200 / 300 vs. Char 3/4/5-grams).
3. Skousen 'The Earliest Text' vs. 1830 First Edition sensitivity check.
4. Leave-One-Document-Out (LODO) jackknife on candidate pool & top-5 feature ablation.
5. Dictation-vs.-writing shift calibration: joseph_smith_holograph vs. joseph_smith_dictated.
6. OCR-noise sensitivity check: Spearman rho between OCR OOV rate and distance to BoM.
7. Aggregated out-of-domain negative-control error matrix across all open-set methods.
"""
from __future__ import annotations

import csv
import json
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

from bom_stylometry.constants import DERIVED_DIR, PROCESSED_DIR, RESULTS_DIR
from bom_stylometry.models.delta import CosineDelta
from bom_stylometry.reporting import (
    build_char_ngram_matrix,
    build_mfw_matrix,
    save_experiment_report,
)


def _rank_candidates_cd(df: pd.DataFrame, bom_cls: str, cand_classes: list[str], n_mfw: int = 200, feat_type: str = "mfw", drop_top_k: int = 0) -> dict[str, float]:
    bom = df[df["author_class"] == bom_cls]
    cand = df[df["author_class"].isin(cand_classes)]
    if len(bom) == 0 or len(cand) == 0:
        return {}
    if feat_type == "mfw":
        X_c, vocab = build_mfw_matrix([s.split() for s in cand["tokens_str"]], n_mfw=n_mfw + drop_top_k)
        if drop_top_k > 0:
            vocab = vocab[drop_top_k:]
            X_c, _ = build_mfw_matrix([s.split() for s in cand["tokens_str"]], vocab=vocab)
        X_b, _ = build_mfw_matrix([s.split() for s in bom["tokens_str"]], vocab=vocab)
    else:
        n_char = int(feat_type.replace("char", ""))
        X_c, vocab = build_char_ngram_matrix([s.split() for s in cand["tokens_str"]], n=n_char, max_features=450)
        X_b, _ = build_char_ngram_matrix([s.split() for s in bom["tokens_str"]], n=n_char, vocab=vocab)

    cd = CosineDelta().fit(X_c, cand["author_class"].to_numpy())
    D = cd.distance_to_centroids(X_b)
    return {str(c): round(float(D[:, i].mean()), 4) for i, c in enumerate(cd.classes_)}


def run() -> None:
    print("=== Experiment 7: Adversarial Self-Audit & Sensitivity Suite ===")
    cand_pool = [
        "joseph_smith_holograph", "joseph_smith_dictated", "rigdon_early",
        "spalding", "cowdery", "pratt", "phelps", "ethan_smith", "pseudo_biblical", "kjv_1769",
    ]

    # 1. Chunk-size sensitivity (1000 vs 2000 vs 5000, Pipeline B controlled)
    chunk_sens = {}
    for sz in (1000, 2000, 5000):
        df = pd.read_parquet(DERIVED_DIR / f"chunks_{sz}_controlled.parquet")
        chunk_sens[f"size_{sz}"] = dict(sorted(
            _rank_candidates_cd(df, "bom_skousen_earliest", cand_pool, n_mfw=200).items(),
            key=lambda kv: kv[1],
        ))
    # Rank correlation between 1k and 5k rankings
    common = [c for c in cand_pool if c in chunk_sens["size_1000"] and c in chunk_sens["size_5000"]]
    rho_1k_5k, p_1k_5k = stats.spearmanr(
        [chunk_sens["size_1000"][c] for c in common],
        [chunk_sens["size_5000"][c] for c in common],
    )

    # 2. Feature-family concordance (MFW 50/100/200/300 & Char 3/4/5)
    df2k = pd.read_parquet(DERIVED_DIR / "chunks_2000_controlled.parquet")
    feat_sens = {
        "mfw_50": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, n_mfw=50).items(), key=lambda kv: kv[1])),
        "mfw_100": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, n_mfw=100).items(), key=lambda kv: kv[1])),
        "mfw_200": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, n_mfw=200).items(), key=lambda kv: kv[1])),
        "mfw_300": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, n_mfw=300).items(), key=lambda kv: kv[1])),
        "char_3": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, feat_type="char3").items(), key=lambda kv: kv[1])),
        "char_4": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, feat_type="char4").items(), key=lambda kv: kv[1])),
        "char_5": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, feat_type="char5").items(), key=lambda kv: kv[1])),
    }
    rho_mfw_c4, p_mfw_c4 = stats.spearmanr(
        [feat_sens["mfw_200"][c] for c in common],
        [feat_sens["char_4"][c] for c in common],
    )

    # 3. Top-feature ablation (drop top 5 and top 15 highest-frequency words!)
    ablation = {
        "full_mfw200": feat_sens["mfw_200"],
        "drop_top5_mfw": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, n_mfw=200, drop_top_k=5).items(), key=lambda kv: kv[1])),
        "drop_top15_mfw": dict(sorted(_rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, n_mfw=200, drop_top_k=15).items(), key=lambda kv: kv[1])),
    }

    # 4. Skousen Earliest Text vs. 1830 First Edition sensitivity
    ed_sk = _rank_candidates_cd(df2k, "bom_skousen_earliest", cand_pool, n_mfw=200)
    ed_30 = _rank_candidates_cd(df2k, "bom_1830", cand_pool, n_mfw=200)
    rho_sk_30, _ = stats.spearmanr([ed_sk[c] for c in common], [ed_30[c] for c in common])
    edition_sensitivity = {
        "skousen_earliest": dict(sorted(ed_sk.items(), key=lambda kv: kv[1])),
        "ed_1830": dict(sorted(ed_30.items(), key=lambda kv: kv[1])),
        "max_abs_delta": round(max(abs(ed_sk[c] - ed_30[c]) for c in common), 4),
        "spearman_rho": round(float(rho_sk_30), 4),
    }

    # 5. Dictation-vs-Writing shift calibration (JS holograph vs JS dictated vs Federalist intra/inter)
    pair_classes = ["joseph_smith_holograph", "joseph_smith_dictated", "fed_hamilton", "fed_madison", "pseudo_biblical", "bom_skousen_earliest", "kjv_1769"]
    psub = df2k[df2k["author_class"].isin(pair_classes)]
    X_p, _ = build_mfw_matrix([s.split() for s in psub["tokens_str"]], n_mfw=200)
    cd_p = CosineDelta().fit(X_p, psub["author_class"].to_numpy())
    # Pairwise centroid-to-centroid Cosine Delta matrix
    C = cd_p.centroids_
    D_cent = np.clip(1.0 - (C @ C.T), 0.0, 2.0)
    cls_idx = {str(c): i for i, c in enumerate(cd_p.classes_)}
    dictation_shift = {
        "js_holo_to_js_dictated": round(float(D_cent[cls_idx["joseph_smith_holograph"], cls_idx["joseph_smith_dictated"]]), 4),
        "fed_hamilton_to_madison": round(float(D_cent[cls_idx["fed_hamilton"], cls_idx["fed_madison"]]), 4),
        "bom_to_js_holograph": round(float(D_cent[cls_idx["bom_skousen_earliest"], cls_idx["joseph_smith_holograph"]]), 4),
        "bom_to_js_dictated": round(float(D_cent[cls_idx["bom_skousen_earliest"], cls_idx["joseph_smith_dictated"]]), 4),
        "bom_to_pseudo_biblical": round(float(D_cent[cls_idx["bom_skousen_earliest"], cls_idx["pseudo_biblical"]]), 4),
        "bom_to_kjv_1769": round(float(D_cent[cls_idx["bom_skousen_earliest"], cls_idx["kjv_1769"]]), 4),
    }

    # 6. OCR-noise correlation check: does document OCR OOV rate correlate with distance to BoM?
    with (PROCESSED_DIR / "corpus_manifest.csv").open("r", encoding="utf-8") as fp:
        ocr_map = {r["doc_id"]: float(r["ocr_error_rate"]) for r in csv.DictReader(fp)}
    cand_only = df2k[df2k["author_class"].isin(cand_pool)].copy()
    X_co, voc_co = build_mfw_matrix([s.split() for s in cand_only["tokens_str"]], n_mfw=200)
    X_bo, _ = build_mfw_matrix([s.split() for s in df2k[df2k["author_class"] == "bom_skousen_earliest"]["tokens_str"]], vocab=voc_co)
    cd_co = CosineDelta().fit(X_co, cand_only["author_class"].to_numpy())
    bom_vec = cd_co._transform_norm(X_bo).mean(axis=0)
    bom_vec /= np.linalg.norm(bom_vec) + 1e-12
    cand_norm = cd_co._transform_norm(X_co)
    cand_only["dist_to_bom"] = 1.0 - (cand_norm @ bom_vec)
    cand_only["ocr_error_rate"] = cand_only["doc_id"].map(ocr_map).fillna(0.0)
    doc_ocr = cand_only.groupby("doc_id")[["dist_to_bom", "ocr_error_rate"]].mean()
    if doc_ocr["ocr_error_rate"].nunique() > 2:
        ocr_rho, ocr_p = stats.spearmanr(doc_ocr["ocr_error_rate"], doc_ocr["dist_to_bom"])
    else:
        ocr_rho, ocr_p = 0.0, 1.0

    # 7. Leave-One-Document-Out (LODO) jackknife stability of closest candidate
    lodo_winners: dict[str, int] = {}
    cand_docs = sorted(cand_only["doc_id"].unique().tolist())
    # Sample up to 30 docs for fast jackknife across multi-doc classes
    for d_drop in cand_docs[:35]:
        keep = cand_only[cand_only["doc_id"] != d_drop]
        if keep["author_class"].nunique() < 3:
            continue
        Xk, _ = build_mfw_matrix([s.split() for s in keep["tokens_str"]], vocab=voc_co)
        cdk = CosineDelta().fit(Xk, keep["author_class"].to_numpy())
        Dk = cdk.distance_to_centroids(X_bo).mean(axis=0)
        winner = str(cdk.classes_[int(np.argmin(Dk))])
        lodo_winners[winner] = lodo_winners.get(winner, 0) + 1

    # 8. Aggregate negative-control error matrix from exp01 & exp04
    agg_controls = {}
    for slug in ("exp01_jockers_vs_ensc", "exp04_open_set_attribution"):
        p = RESULTS_DIR / f"{slug}.json"
        if p.exists():
            agg_controls[slug] = json.loads(p.read_text(encoding="utf-8")).get("control_group_sanity_check", {})

    print(
        f"  Stability: 1k vs 5k rho={rho_1k_5k:.3f} | MFW vs Char4 rho={rho_mfw_c4:.3f} | "
        f"Skousen vs 1830 rho={rho_sk_30:.3f} (max_delta={edition_sensitivity['max_abs_delta']:.4f}) | "
        f"OCR corr rho={ocr_rho:.3f} (p={ocr_p:.3f})"
    )

    save_experiment_report(
        slug="exp07_adversarial_audit",
        title="Experiment 7: Adversarial Self-Audit, Stability & Confounder Diagnostics",
        dataset_state={
            "chunk_sizes_tested": [1000, 2000, 5000],
            "features_tested": ["MFW-50", "MFW-100", "MFW-200", "MFW-300", "Char-3", "Char-4", "Char-5", "Drop-Top-5", "Drop-Top-15"],
            "editions_compared": ["Skousen Earliest Text (2009)", "1830 First Edition (OpenScripture)"],
            "pipeline_default": "Pipeline B (KJV + Formula Masked)",
        },
        control_sanity=agg_controls,
        primary_results={
            "chunk_size_sensitivity": chunk_sens,
            "chunk_1k_vs_5k_spearman": {"rho": round(float(rho_1k_5k), 4), "p": round(float(p_1k_5k), 5)},
            "feature_family_concordance": feat_sens,
            "mfw200_vs_char4_spearman": {"rho": round(float(rho_mfw_c4), 4), "p": round(float(p_mfw_c4), 5)},
            "top_feature_ablation": ablation,
            "skousen_vs_1830_sensitivity": edition_sensitivity,
            "dictation_shift_calibration": dictation_shift,
            "ocr_noise_correlation": {
                "n_candidate_docs": len(doc_ocr),
                "spearman_rho": round(float(ocr_rho), 4),
                "spearman_p": round(float(ocr_p), 5),
            },
            "lodo_jackknife_closest_class_counts": lodo_winners,
        },
        falsification_confounders=[
            "Dictation-vs.-writing shift calibration reveals how far oral dictation + scribal mediation (JS holograph -> JS dictated) can move a single author in stylometric space relative to two distinct authors (Hamilton -> Madison).",
            "Any candidate ranking that flips between MFW-200 and Char-4-grams or between 1k and 5k chunks should be treated as unstable / hypothesis-generating rather than robust.",
            "Comparing Skousen Earliest Text vs. 1830 First Edition quantifies whether John Gilbert / Oliver Cowdery's 1830 typesetting/copying changes stylometric distances.",
        ],
    )


if __name__ == "__main__":
    run()
