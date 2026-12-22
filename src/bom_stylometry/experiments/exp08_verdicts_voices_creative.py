"""Experiment 8 (V2 Rework): Conclusion-First Verdict Matrix, Voice Distinctness & Creative Forensics.

Computes on BOTH Pipeline A (raw) and Pipeline B (controlled KJV + formula masked):
1. Suspect Plausibility Matrix:
   - Spalding, Rigdon (early 1835-1838), Ethan Smith, Cowdery, Pratt, Phelps,
     Joseph Smith Holograph, Joseph Smith Dictated, KJV 1769, Pseudo-Biblical.
   - Multi-method evidence: MFW-200 Cosine Delta (with calibrated Federalist
     same-author p50/p95 & different-author p50 yardsticks), Char-4 Cosine Delta,
     General Impostors (with & without PB controls), ENSC open-set accept rate,
     strict personal relative `which` % + chi-square p vs. BoM, rare 4-gram rate,
     word count, chunk count, and rule-based verdict band + evidence rationale.
2. Signature Words Duel (Monroe et al. 2008 Log-Odds Ratio with Informative Dirichlet Prior):
   - Top 10 overused & top 10 underused words (proper nouns excluded) for each
     external candidate vs. BoM, and for each major internal voice vs. rest of BoM.
3. Internal Voice Distinctness Matrix & Leave-One-Block-Out Confusion Matrix:
   - 6x6 pairwise Cosine Delta distance + pairwise PERMANOVA R^2/p + LOBO accuracy
     for (Nephi, Jacob, Alma, Mormon, Moroni, God) vs. Federalist / Bleak House / Twain.
4. Creative A — 239-Chapter "Stylometric Genome Strip":
   - Every chapter in canonical & 1829 dictation order with KJV %, therefore/wherefore
     balance, distance to key external references, and PC1 coordinate (stats only, NO text).
5. Creative B — 350-Year Historical Nearest-Neighbor Leaderboard (1500-1863):
   - Top 25 individual documents (>=1,500 words) across the full corpus ranked by
     MFW-200 Cosine Delta to Skousen's Earliest Text (Pipeline B).
6. Creative C — Iconic Passages Deep-Dive:
   - 7 landmark BoM sections profiled on KJV %, personal `which` %, `therefore` %,
     closest external neighbor, and open-set ENSC status.
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.metrics import f1_score, silhouette_score

from bom_stylometry.constants import (
    BOM_CANONICAL_BOOKS,
    BOM_DICTATION_BOOKS,
    DERIVED_DIR,
    PROCESSED_DIR,
    PROCESSED_TEXTS_DIR,
    RESULTS_DIR,
)
from bom_stylometry.models.delta import CosineDelta
from bom_stylometry.models.eme_syntax import extract_personal_relatives
from bom_stylometry.models.ensc import OpenSetENSC, UNKNOWN_LABEL
from bom_stylometry.reporting import (
    build_char_ngram_matrix,
    build_mfw_matrix,
    save_experiment_report,
)

CANDIDATE_ORDER = [
    "spalding",
    "rigdon_early",
    "ethan_smith",
    "cowdery",
    "pratt",
    "phelps",
    "joseph_smith_holograph",
    "joseph_smith_dictated",
    "kjv_1769",
    "pseudo_biblical",
]

DISPLAY_LABELS = {
    "spalding": "Solomon Spalding (Oberlin MS, 1812)",
    "rigdon_early": "Sidney Rigdon (Early Signed, 1835–38)",
    "ethan_smith": "Ethan Smith (View of the Hebrews, 1823–25)",
    "cowdery": "Oliver Cowdery (Letters I–VIII, 1834–35)",
    "pratt": "Parley P. Pratt (Treatises, 1837–74)",
    "phelps": "W. W. Phelps (Signed Letters, 1834–36)",
    "joseph_smith_holograph": "Joseph Smith (Verified Holographs, 1829–39)",
    "joseph_smith_dictated": "Joseph Smith (Clerk-Dictated / D&C, 1828–39)",
    "kjv_1769": "1769 Blayney KJV (Reference Baseline)",
    "pseudo_biblical": "Pseudo-Biblical Controls (1740–1863)",
}

INTERNAL_VOICES = ["Nephi", "Jacob", "Alma", "Mormon", "Moroni", "God"]

# Exclude unmistakable BoM proper nouns & high-variance content names from signature-word duels
# so Monroe log-odds highlights *style* rather than character names!
PROPER_NOUN_EXCLUDE = {
    "nephi", "nephites", "nephite", "laman", "lamanites", "lamanite", "lehi", "lemuel", "sam",
    "zoram", "zoramites", "jacob", "enos", "jarom", "omni", "mosiah", "benjamin", "zeniff",
    "limhi", "noah", "abinadi", "alma", "amulek", "zeezrom", "ammon", "aaron", "omner", "himni",
    "lamoni", "helaman", "moroni", "moronihah", "pahoran", "teancum", "amalickiah", "ammoron",
    "giddianhi", "lachoneus", "samuel", "mormon", "ether", "jared", "jaredites", "coriantumr",
    "shiz", "mahonri", "orihor", "korihor", "sherem", "zarahemla", "bountiful", "jerusalem",
    "israel", "judah", "zion", "jews", "gentiles", "egypt", "babylon", "assyria", "sidon",
    "cumorah", "desolation", "manti", "gideon", "ammonihah", "melek", "antionum", "kishkumen",
    "gadianton", "corianton", "shiblon", "kumen", "josh", "christ", "jesus", "messiah",
    "god", "lord", "isaiah", "moses", "abraham", "isaac", "david", "melchizedek", "john",
    "joseph", "phelps", "cowdery", "rigdon", "smith", "spalding", "kirtland", "nauvoo",
    "ohio", "missouri", "york", "america", "american", "americans", "indians", "indian",
    "hebrews", "hebrew", "rome", "roman", "romans", "france", "french", "britain", "british",
    "england", "english", "washington", "jefferson", "napoleon", "hamilton", "madison",
    "laban", "ishmael", "sariah", "mulek", "amlici", "nehor", "akish", "shule", "omer",
    "riplakish", "moron", "corihor", "haran", "kib", "com", "heth", "shez", "kim", "levi",
    "emeron", "jeshua", "gid", "hagoth", "antipus", "ammaron", "zenephi", "lehor",
    "abish", "anti", "antionah", "aaron", "amaleki", "chemish", "abinadom", "zeenos", "zenock",
    "amulon", "himni", "sebus", "shemlon", "shilom", "jershon", "rm", "pp", "vol", "chap",
    "fabius", "dromio", "lobo", "else", "page", "letter", "brother", "dear", "sir", "mr",
    "esther", "dickens", "spalding", "ulmer", "mam", "mams", "ham", "bambo", "hananiah",
}

ICONIC_PASSAGES = [
    ("1ne_8_14", "1 Nephi 8–14 (Tree of Life & Vision)", "1-nephi", 8, 14),
    ("2ne_12_24", "2 Nephi 12–24 (Isaiah Chapters)", "2-nephi", 12, 24),
    ("mosiah_2_5", "Mosiah 2–5 (King Benjamin's Sermon)", "mosiah", 2, 5),
    ("alma_32_34", "Alma 32–34 (Zoramite Faith Sermons)", "alma", 32, 34),
    ("alma_54_61", "Alma 54–61 (War Epistles)", "alma", 54, 61),
    ("ether_1_15", "Ether 1–15 (Book of Ether)", "ether", 1, 15),
    ("moroni_7_10", "Moroni 7–10 (Closing Sermons)", "moroni", 7, 10),
]


def _load_json_safe(name: str) -> dict[str, Any]:
    p = RESULTS_DIR / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _monroe_log_odds(
    counts_a: Counter[str],
    counts_b: Counter[str],
    bg_counts: Counter[str],
    top_k: int = 10,
    min_total: int = 12,
    prior_weight: float = 0.01,
) -> dict[str, list[dict[str, Any]]]:
    """Monroe, Colaresi & Quinn (2008) Fightin' Words log-odds ratio with informative Dirichlet prior."""
    n_a = sum(counts_a.values())
    n_b = sum(counts_b.values())
    n_bg = sum(bg_counts.values())
    if n_a == 0 or n_b == 0 or n_bg == 0:
        return {"overused_in_a": [], "underused_in_a": []}

    alpha_0 = max(float(n_bg) * prior_weight, 50.0)
    # Build shared vocab of words meeting min_total and not in proper-noun stoplist
    vocab = [
        w for w, c in (counts_a + counts_b).items()
        if c >= min_total and len(w) >= 2 and w.isalpha() and w not in PROPER_NOUN_EXCLUDE
    ]
    rows = []
    for w in vocab:
        ya = counts_a.get(w, 0)
        yb = counts_b.get(w, 0)
        # Informative Dirichlet prior proportional to background frequency
        a_w = max((bg_counts.get(w, 0) / n_bg) * alpha_0, 0.5)
        num_a = ya + a_w
        den_a = (n_a + alpha_0) - num_a
        num_b = yb + a_w
        den_b = (n_b + alpha_0) - num_b
        if den_a <= 0 or den_b <= 0:
            continue
        delta = np.log(num_a / den_a) - np.log(num_b / den_b)
        var = (1.0 / num_a) + (1.0 / num_b)
        z = float(delta / np.sqrt(var))
        rows.append({
            "word": w,
            "z_score": round(z, 2),
            "log_odds": round(float(delta), 3),
            "rate_per_1k_a": round(1000.0 * ya / n_a, 2),
            "rate_per_1k_b": round(1000.0 * yb / n_b, 2),
            "count_a": int(ya),
            "count_b": int(yb),
        })

    rows.sort(key=lambda r: -r["z_score"])
    over = [r for r in rows if r["z_score"] > 0][:top_k]
    under = sorted([r for r in rows if r["z_score"] < 0], key=lambda r: r["z_score"])[:top_k]
    return {"overused_in_a": over, "underused_in_a": under}


def _cosine_delta_dist_matrix(X: np.ndarray) -> np.ndarray:
    std = np.where(X.std(axis=0, ddof=1) == 0, 1e-12, X.std(axis=0, ddof=1))
    Z = (X - X.mean(axis=0)) / std
    norms = np.where(np.linalg.norm(Z, axis=1, keepdims=True) == 0, 1e-12, np.linalg.norm(Z, axis=1, keepdims=True))
    U = Z / norms
    return np.clip(1.0 - (U @ U.T), 0.0, 2.0)


def _permanova_pair(D: np.ndarray, labels: np.ndarray, n_perm: int = 299, seed: int = 42) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    n = D.shape[0]
    D2 = D ** 2
    sst = D2.sum() / (2.0 * n)
    uniq = np.unique(labels)
    if len(uniq) != 2 or n <= 2 or sst <= 1e-12:
        return 0.0, 1.0

    def _ssw(lab: np.ndarray) -> float:
        s = 0.0
        for g in uniq:
            idx = np.where(lab == g)[0]
            if len(idx) > 1:
                s += D2[np.ix_(idx, idx)].sum() / (2.0 * len(idx))
        return s

    ssw_obs = _ssw(labels)
    ssa_obs = max(sst - ssw_obs, 0.0)
    r2_obs = ssa_obs / sst
    f_obs = ssa_obs / max(ssw_obs / (n - 2), 1e-12)
    hits = 0
    for _ in range(n_perm):
        lp = rng.permutation(labels)
        ssw_p = _ssw(lp)
        ssa_p = max(sst - ssw_p, 0.0)
        f_p = ssa_p / max(ssw_p / (n - 2), 1e-12)
        if f_p >= f_obs - 1e-12:
            hits += 1
    return round(float(r2_obs), 4), round(float((hits + 1) / (n_perm + 1)), 4)


def _lobo_eval(X: np.ndarray, y: np.ndarray) -> dict[str, Any]:
    """Leave-One-Block-Out Cosine Delta classification + confusion matrix."""
    n = len(y)
    classes = sorted(np.unique(y).tolist())
    cls_to_i = {c: i for i, c in enumerate(classes)}
    preds = []
    for i in range(n):
        tr = np.ones(n, dtype=bool)
        tr[i] = False
        # Require at least 1 training block per class
        cd = CosineDelta().fit(X[tr], y[tr])
        pred_lbl, _ = cd.predict(X[i : i + 1], use_open_set=False)
        preds.append(str(pred_lbl[0]))

    y_arr = np.asarray(y, dtype=str)
    p_arr = np.asarray(preds, dtype=str)
    acc = float(np.mean(y_arr == p_arr))
    macro_f1 = float(f1_score(y_arr, p_arr, labels=classes, average="macro", zero_division=0))
    chance = float(max(Counter(y_arr.tolist()).values()) / max(n, 1))
    cm = [[0 for _ in classes] for _ in classes]
    for yt, yp in zip(y_arr, p_arr):
        cm[cls_to_i[yt]][cls_to_i[yp]] += 1
    return {
        "classes": classes,
        "n_blocks": n,
        "lobo_accuracy": round(acc, 4),
        "lobo_macro_f1": round(macro_f1, 4),
        "majority_chance_baseline": round(chance, 4),
        "confusion_matrix": cm,
    }


def _build_voice_blocks(pipe: str, target_words: int = 1600) -> pd.DataFrame:
    """Build pure-metadata blocks for the 6 major internal BoM voices."""
    key = "tokens_raw" if pipe == "raw" else "tokens_controlled"
    rows = []
    with (DERIVED_DIR / "bom_earliest_verses.jsonl").open("r", encoding="utf-8") as fp:
        for line in fp:
            rows.append(json.loads(line))
    rows.sort(key=lambda r: (r["book_slug"], r["chapter"], r["verse"]))

    # Group tokens by claimed narrator (in canonical order), then split into non-overlapping blocks
    by_narr: dict[str, list[str]] = {}
    for r in rows:
        narr = r["claimed_narrator"]
        if narr in INTERNAL_VOICES and r[key]:
            by_narr.setdefault(narr, []).extend(r[key].split())

    blocks = []
    for narr in INTERNAL_VOICES:
        toks = by_narr.get(narr, [])
        for start in range(0, len(toks), target_words):
            chunk = toks[start : start + target_words]
            if len(chunk) >= int(target_words * 0.55):
                blocks.append({"voice": narr, "word_count": len(chunk), "tokens": chunk})
    return pd.DataFrame(blocks)


def _calibrate_distance_yardsticks(df: pd.DataFrame, vocab_200: list[str]) -> dict[str, float]:
    """Calibrate same-author vs. different-author MFW-200 Cosine Delta distances on Federalist + 19c impostors."""
    fed = df[df["author_class"].isin(["fed_hamilton", "fed_madison"])].copy()
    imp = df[df["author_class"].isin(["impostor_cooper", "impostor_irving", "impostor_emerson", "impostor_longfellow", "impostor_dickens"])].copy()
    X_fed, _ = build_mfw_matrix([s.split() for s in fed["tokens_str"]], vocab=vocab_200)
    X_imp, _ = build_mfw_matrix([s.split() for s in imp["tokens_str"]], vocab=vocab_200)
    y_fed = fed["author_class"].to_numpy()
    docs_fed = fed["doc_id"].to_numpy()

    test_m = np.zeros(len(fed), dtype=bool)
    for cls in ("fed_hamilton", "fed_madison"):
        ds = sorted(np.unique(docs_fed[y_fed == cls]).tolist())
        hold = set(ds[::4])
        for i in range(len(fed)):
            if y_fed[i] == cls and docs_fed[i] in hold:
                test_m[i] = True
    tr_m = ~test_m
    bg_X = np.vstack([X_fed[tr_m], X_imp])
    cd = CosineDelta().fit(X_fed[tr_m], y_fed[tr_m], rejection_quantile=0.95, background_X=bg_X)
    D_pos = cd.distance_to_centroids(X_fed[test_m])
    D_imp = cd.distance_to_centroids(X_imp)
    same_d, diff_fed_d = [], []
    for i, idx in enumerate(np.where(test_m)[0]):
        cls_true = y_fed[idx]
        for k, cls in enumerate(cd.classes_):
            if cls == cls_true:
                same_d.append(float(D_pos[i, k]))
            else:
                diff_fed_d.append(float(D_pos[i, k]))
    diff_oos_d = D_imp.min(axis=1).tolist()
    return {
        "same_author_p50": round(float(np.median(same_d)), 4),
        "same_author_p90": round(float(np.quantile(same_d, 0.90)), 4),
        "same_author_p95": round(float(np.quantile(same_d, 0.95)), 4),
        "diff_author_similar_genre_p50": round(float(np.median(diff_fed_d)), 4),
        "diff_author_oos_p50": round(float(np.median(diff_oos_d)), 4),
        "diff_author_oos_p10": round(float(np.quantile(diff_oos_d, 0.10)), 4),
    }


def _verdict_for(
    cls: str,
    dist_mfw: float | None,
    gi_with_pb: float | None,
    gi_no_pb: float | None,
    ensc_accept: float | None,
    which_p: float | None,
    yard: dict[str, float],
) -> tuple[str, str]:
    """Transparent, rule-based verdict band derived strictly from calibrated thresholds."""
    if cls in ("kjv_1769", "pseudo_biblical"):
        if cls == "kjv_1769":
            return (
                "REFERENCE_BASELINE",
                f"Benchmark archaic scripture register (Cosine Delta {dist_mfw:.3f}, GI+PB {gi_with_pb:.2f}); explains biblical syntax baseline, not 19c authorship.",
            )
        return (
            "REFERENCE_BASELINE",
            f"Register control corpus (Cosine Delta {dist_mfw:.3f}, GI+PB {gi_with_pb:.2f}); shows how biblical pastiche alone compresses distance to the BoM.",
        )

    if gi_with_pb is not None and gi_with_pb >= 0.60:
        if cls == "joseph_smith_dictated":
            return (
                "CLOSEST_PROXIMITY_CONFOUNDED",
                f"Closest 19c class (GI+PB {gi_with_pb:.2f}, Δ={dist_mfw:.3f}), but strongly confounded by shared dictation/revelation register and clerk mediation vs. pure JS holographs.",
            )
        return (
            "REGISTER_CONFOUNDED",
            f"High GI+PB ({gi_with_pb:.2f}, Δ={dist_mfw:.3f}), but register/genre overlap must be separated from sole authorship.",
        )

    # Check if dropping PB controls inflated this suspect artificially
    if (gi_no_pb is not None and gi_with_pb is not None) and (gi_no_pb - gi_with_pb >= 0.25) and gi_with_pb >= 0.20:
        return (
            "REGISTER_CONFOUNDED",
            f"GI drops sharply from {gi_no_pb:.2f} → {gi_with_pb:.2f} when pseudo-biblical controls are added (Δ={dist_mfw:.3f}); apparent similarity tracks biblical register.",
        )

    same_p95 = yard["same_author_p95"]
    if (dist_mfw is not None and dist_mfw >= same_p95) and (gi_with_pb is None or gi_with_pb < 0.35):
        w_note = " & diverges sharply on personal 'which'" if (which_p is not None and which_p < 0.01) else ""
        return (
            "IMPLAUSIBLE",
            f"Rejected as sole author: Δ={dist_mfw:.3f} exceeds calibrated same-author p95 ({same_p95:.3f}), GI+PB={gi_with_pb:.2f}, ENSC accept={(ensc_accept or 0)*100:.1f}%{w_note}.",
        )

    return (
        "WEAK_OR_CONFOUNDED",
        f"Weak/ambiguous signal (Δ={dist_mfw:.3f}, GI+PB={gi_with_pb:.2f}, ENSC accept={(ensc_accept or 0)*100:.1f}%); insufficient to support authorship over register baselines.",
    )


def _readable_doc_title(doc_id: str, author: str, year: int) -> str:
    parts = doc_id.split("__")
    slug = parts[-1] if len(parts) >= 4 else doc_id
    slug = slug.replace("_", " ").strip()
    if len(slug) > 52:
        slug = slug[:49].rstrip() + "..."
    return f"{slug.title()} ({year})" if year else slug.title()


def _run_pipeline(pipe: str, exp01: dict, exp02: dict, exp04: dict, manifest_df: pd.DataFrame) -> dict[str, Any]:
    df = pd.read_parquet(DERIVED_DIR / f"chunks_2000_{pipe}.parquet")
    bom = df[df["author_class"] == "bom_skousen_earliest"].copy()
    cand_df = df[df["author_class"].isin(CANDIDATE_ORDER)].copy()
    imp_df = df[df["author_class"].isin([
        "impostor_cooper", "impostor_irving", "impostor_hawthorne",
        "impostor_melville", "impostor_emerson", "impostor_longfellow", "impostor_dickens",
    ])].copy()

    # Balanced vocab aligned with exp04
    def _cap(sub: pd.DataFrame, k: int) -> pd.DataFrame:
        return sub if len(sub) <= k else sub.iloc[np.linspace(0, len(sub) - 1, k).astype(int)]

    vocab_src = pd.concat([_cap(bom, 60), _cap(cand_df, 140), _cap(imp_df, 80)], axis=0)
    _, vocab_200 = build_mfw_matrix([s.split() for s in vocab_src["tokens_str"]], n_mfw=200)
    _, vocab_c4 = build_char_ngram_matrix([s.split() for s in _cap(vocab_src, 140)["tokens_str"]], n=4, max_features=500)

    yard = _calibrate_distance_yardsticks(df, vocab_200)

    # Pull exact precomputed metrics from exp01 & exp04 for consistency
    e4p = exp04["primary_results"][pipe]
    cd_mfw_map = e4p["cosine_delta_with_pb_and_kjv"]["mean_distance_to_bom"]
    cd_c4_map = e4p["cosine_delta_char4_with_pb_and_kjv"]["mean_distance_to_bom"]
    gi_pb_map = e4p["general_impostors_with_pb_and_kjv"]
    gi_nopb_map = e4p["general_impostors_without_pb"]
    reuse_map = e4p.get("rare_4gram_reuse", {}).get("by_class", {})

    # ENSC acceptance shares (Regime D has PB controls; Regime C has JS dictated!)
    e1p = exp01["primary_results"]["skousen_earliest_text_regimes"][pipe]
    ensc_d_shares = e1p["D_with_pseudo_biblical_controls"]["open_ensc_shares"]
    ensc_c_shares = e1p["C_with_js_holo_and_dictated"]["open_ensc_shares"]

    # Strict personal relative 'which' per class + chi-square p vs BoM
    bom_toks_all = " ".join(bom["tokens_str"].tolist()).split()
    bom_pr = extract_personal_relatives(bom_toks_all, strict=True)["counts"]
    bom_which = bom_pr["which"]
    bom_other = bom_pr["who_whom_whose"] + bom_pr["that"]

    # Corpus stats from manifest
    m_incl = manifest_df[manifest_df["included_primary"]]

    suspect_rows = []
    # Also compute Monroe Log-Odds Signature Words Duel (candidate vs BoM)
    bom_word_cnt = Counter(bom_toks_all)
    # Background = union of BoM + all candidates + impostors sample
    bg_cnt = Counter(bom_word_cnt)
    cand_word_cnts: dict[str, Counter[str]] = {}
    for cls in CANDIDATE_ORDER:
        sub_toks = " ".join(df[df["author_class"] == cls]["tokens_str"].tolist()).split()
        cc = Counter(sub_toks)
        cand_word_cnts[cls] = cc
        bg_cnt.update(cc)
    for t_str in _cap(imp_df, 60)["tokens_str"].tolist():
        bg_cnt.update(t_str.split())

    sig_words_suspects: dict[str, Any] = {}
    for cls in CANDIDATE_ORDER:
        sub_m = m_incl[m_incl["author_class"] == cls]
        sub_chunks = df[df["author_class"] == cls]
        sub_toks = list(cand_word_cnts[cls].elements())
        pr = extract_personal_relatives(sub_toks, strict=True)["counts"]
        w_c = pr["which"]
        o_c = pr["who_whom_whose"] + pr["that"]
        w_tot = w_c + o_c
        w_pct = round(100.0 * w_c / w_tot, 2) if w_tot > 0 else None
        if w_tot >= 5 and (bom_which + bom_other) >= 5:
            _, p_val = stats.fisher_exact([[w_c, o_c], [bom_which, bom_other]])
            p_val_out = float(p_val)
        else:
            p_val_out = None

        d_mfw = cd_mfw_map.get(cls)
        d_c4 = cd_c4_map.get(cls)
        g_pb = gi_pb_map.get(cls, {}).get("mean")
        g_nopb = gi_nopb_map.get(cls, {}).get("mean")
        ensc_acc = float(ensc_c_shares.get(cls, 0.0)) if cls == "joseph_smith_dictated" else float(ensc_d_shares.get(cls, 0.0))
        r4g = reuse_map.get(cls, {}).get("shared_per_10k_words")

        verdict_band, rationale = _verdict_for(cls, d_mfw, g_pb, g_nopb, ensc_acc, p_val_out, yard)
        suspect_rows.append({
            "author_class": cls,
            "display_label": DISPLAY_LABELS[cls],
            "is_reference": cls in ("kjv_1769", "pseudo_biblical"),
            "word_count": int(sub_m["word_count"].sum()),
            "n_docs": int(len(sub_m)),
            "n_chunks_2k": int(len(sub_chunks)),
            "mean_oov_rate": round(float(sub_m["ocr_error_rate"].mean()), 4) if len(sub_m) else 0.0,
            "cosine_delta_mfw200": d_mfw,
            "cosine_delta_char4": d_c4,
            "gi_score_with_pb": g_pb,
            "gi_score_no_pb": g_nopb,
            "ensc_accept_rate": round(ensc_acc, 4),
            "personal_which_pct": w_pct,
            "personal_which_n": int(w_tot),
            "personal_which_p_vs_bom": round(p_val_out, 6) if p_val_out is not None else None,
            "rare_4gram_per10k": r4g,
            "verdict_band": verdict_band,
            "evidence_rationale": rationale,
        })

        # Monroe signature words: candidate (A) vs BoM (B)
        sig_words_suspects[cls] = _monroe_log_odds(
            cand_word_cnts[cls], bom_word_cnt, bg_cnt, top_k=10, min_total=10, prior_weight=0.01
        )

    # Sort matrix: reference baselines last, otherwise by MFW-200 distance ascending
    suspect_rows.sort(key=lambda r: (1 if r["is_reference"] else 0, r["cosine_delta_mfw200"] if r["cosine_delta_mfw200"] is not None else 9.9))

    # --- 3. Internal Voice Distinctness Matrix & LOBO Confusion Matrix ---
    vdf = _build_voice_blocks(pipe, target_words=1600)
    Xv, _ = build_mfw_matrix(vdf["tokens"].tolist(), n_mfw=150)
    Dv = _cosine_delta_dist_matrix(Xv)
    yv = vdf["voice"].to_numpy()
    voice_present = [v for v in INTERNAL_VOICES if v in set(yv.tolist())]

    # Pairwise centroid Cosine Delta distance & pairwise PERMANOVA R^2/p
    cd_v = CosineDelta().fit(Xv, yv)
    C_v = cd_v.centroids_
    v_cls_idx = {str(c): i for i, c in enumerate(cd_v.classes_)}
    dist_mat = []
    r2_mat = []
    p_mat = []
    for va in voice_present:
        d_row, r2_row, p_row = [], [], []
        for vb in voice_present:
            if va == vb:
                d_row.append(0.0)
                r2_row.append(0.0)
                p_row.append(1.0)
            else:
                d_val = float(np.clip(1.0 - (C_v[v_cls_idx[va]] @ C_v[v_cls_idx[vb]]), 0.0, 2.0))
                mask = np.isin(yv, [va, vb])
                sub_X = Xv[mask]
                sub_y = yv[mask]
                sub_D = _cosine_delta_dist_matrix(sub_X)
                r2_v, p_v = _permanova_pair(sub_D, sub_y, n_perm=299)
                d_row.append(round(d_val, 4))
                r2_row.append(r2_v)
                p_row.append(p_v)
        dist_mat.append(d_row)
        r2_mat.append(r2_row)
        p_mat.append(p_row)

    lobo_bom = _lobo_eval(Xv, yv)
    voice_sil = round(float(silhouette_score(Dv, yv, metric="precomputed")), 4) if len(voice_present) >= 2 else 0.0

    # Yardsticks LOBO accuracy (Federalist, Bleak House, Twain)
    yard_lobo = {}
    df_raw = pd.read_parquet(DERIVED_DIR / "chunks_2000_raw.parquet")
    for yname, yclasses in [
        ("federalist_multi_author", ["fed_hamilton", "fed_madison", "fed_jay"]),
        ("bleak_house_single_author_multivoice", ["bleak_house_esther", "bleak_house_omniscient"]),
        ("twain_single_author_archaic_shift", ["twain_archaic_pastiche", "twain_modern"]),
    ]:
        sub_y = df_raw[df_raw["author_class"].isin(yclasses)].copy()
        if sub_y["author_class"].nunique() >= 2:
            Xy, _ = build_mfw_matrix([s.split() for s in sub_y["tokens_str"]], n_mfw=150)
            Dy = _cosine_delta_dist_matrix(Xy)
            yl = sub_y["author_class"].to_numpy()
            lb = _lobo_eval(Xy, yl)
            yard_lobo[yname] = {
                "lobo_accuracy": lb["lobo_accuracy"],
                "lobo_macro_f1": lb["lobo_macro_f1"],
                "majority_chance_baseline": lb["majority_chance_baseline"],
                "silhouette": round(float(silhouette_score(Dy, yl, metric="precomputed")), 4),
                "n_blocks": lb["n_blocks"],
            }

    # Voice Monroe Log-Odds Signature Words (each voice vs. rest of BoM)
    voice_tok_cnts: dict[str, Counter[str]] = {}
    bom_v_bg: Counter[str] = Counter()
    for vn in voice_present:
        c = Counter()
        for toks in vdf[vdf["voice"] == vn]["tokens"].tolist():
            c.update(toks)
        voice_tok_cnts[vn] = c
        bom_v_bg.update(c)
    sig_words_voices = {}
    for vn in voice_present:
        rest = bom_v_bg - voice_tok_cnts[vn]
        sig_words_voices[vn] = _monroe_log_odds(voice_tok_cnts[vn], rest, bom_v_bg, top_k=10, min_total=6, prior_weight=0.02)

    return {
        "calibration_yardsticks": yard,
        "bom_personal_which_strict_pct": round(100.0 * bom_which / max(bom_which + bom_other, 1), 2),
        "bom_personal_which_strict_n": int(bom_which + bom_other),
        "suspect_plausibility_matrix": suspect_rows,
        "signature_words_suspects": sig_words_suspects,
        "voice_distinctness": {
            "voices": voice_present,
            "block_counts": {vn: int((vdf["voice"] == vn).sum()) for vn in voice_present},
            "silhouette": voice_sil,
            "pairwise_cosine_delta": dist_mat,
            "pairwise_permanova_r2": r2_mat,
            "pairwise_permanova_p": p_mat,
            "lobo_eval": lobo_bom,
            "yardstick_lobo": yard_lobo,
        },
        "signature_words_voices": sig_words_voices,
    }


def _build_genome_strip_239(pipe: str) -> list[dict[str, Any]]:
    """Creative A: Every single BoM chapter (1..239) with canonical & dictation metadata + distances."""
    key = "tokens_raw" if pipe == "raw" else "tokens_controlled"
    canon_rank = {s: i for i, (s, _) in enumerate(BOM_CANONICAL_BOOKS)}
    dict_rank = {s: i for i, (s, _, _) in enumerate(BOM_DICTATION_BOOKS)}

    chapters: dict[tuple[str, int], dict[str, Any]] = {}
    with (DERIVED_DIR / "bom_earliest_verses.jsonl").open("r", encoding="utf-8") as fp:
        for line in fp:
            v = json.loads(line)
            k = (v["book_slug"], int(v["chapter"]))
            ch = chapters.setdefault(k, {
                "book_slug": v["book_slug"],
                "book": v["book"],
                "chapter": int(v["chapter"]),
                "dictation_window": v["dictation_window"],
                "raw_words": 0,
                "kjv_words": 0,
                "ctrl_words": 0,
                "tokens": [],
                "narrators": Counter(),
                "genres": Counter(),
                "min_dict_pos": v["mosiah_priority_order"],
            })
            ch["raw_words"] += int(v["raw_word_count"])
            ch["kjv_words"] += int(v["kjv_masked_word_count"])
            ch["ctrl_words"] += int(v["controlled_word_count"])
            if v[key]:
                ch["tokens"].extend(v[key].split())
            ch["narrators"][v["claimed_narrator"]] += int(v["raw_word_count"])
            ch["genres"][v["genre"]] += int(v["raw_word_count"])
            if v["mosiah_priority_order"] < ch["min_dict_pos"]:
                ch["min_dict_pos"] = v["mosiah_priority_order"]

    ch_list = sorted(chapters.values(), key=lambda x: (canon_rank.get(x["book_slug"], 99), x["chapter"]))
    dict_sorted = sorted(chapters.values(), key=lambda x: (dict_rank.get(x["book_slug"], 99), x["chapter"]))
    dict_idx_map = {(c["book_slug"], c["chapter"]): i + 1 for i, c in enumerate(dict_sorted)}

    # Fit Cosine Delta centroids for key external references using chunks_2000_{pipe}
    df = pd.read_parquet(DERIVED_DIR / f"chunks_2000_{pipe}.parquet")
    ref_classes = ["joseph_smith_dictated", "joseph_smith_holograph", "pseudo_biblical", "kjv_1769", "spalding", "rigdon_early", "ethan_smith"]
    ref_df = df[df["author_class"].isin(ref_classes)].copy()
    _, vocab_150 = build_mfw_matrix([s.split() for s in ref_df["tokens_str"]], n_mfw=150)
    X_ref, _ = build_mfw_matrix([s.split() for s in ref_df["tokens_str"]], vocab=vocab_150)
    cd = CosineDelta().fit(X_ref, ref_df["author_class"].to_numpy())
    ref_idx = {str(c): i for i, c in enumerate(cd.classes_)}

    X_ch, _ = build_mfw_matrix([c["tokens"] for c in ch_list], vocab=vocab_150)
    D_ch = cd.distance_to_centroids(X_ch)

    # PC1 across chapters (standardized MFW-150)
    Z_ch = (X_ch - X_ch.mean(axis=0)) / np.where(X_ch.std(axis=0) == 0, 1e-12, X_ch.std(axis=0))
    pc1 = PCA(n_components=1, random_state=42).fit_transform(Z_ch)[:, 0]

    out = []
    for i, c in enumerate(ch_list):
        toks = c["tokens"]
        th = sum(1 for t in toks if t == "therefore")
        wh = sum(1 for t in toks if t == "wherefore")
        tot_tw = th + wh
        bal = round(th / tot_tw, 3) if tot_tw > 0 else None
        out.append({
            "chapter_index_canonical": i + 1,
            "chapter_index_dictation": dict_idx_map[(c["book_slug"], c["chapter"])],
            "book_slug": c["book_slug"],
            "book": c["book"],
            "chapter": c["chapter"],
            "label": f"{c['book']} {c['chapter']}",
            "dictation_window": c["dictation_window"],
            "claimed_narrator": c["narrators"].most_common(1)[0][0] if c["narrators"] else "Unknown",
            "genre": c["genres"].most_common(1)[0][0] if c["genres"] else "narrative",
            "raw_words": c["raw_words"],
            "controlled_words": c["ctrl_words"],
            "kjv_pct": round(100.0 * c["kjv_words"] / max(c["raw_words"], 1), 1),
            "therefore_count": int(th),
            "wherefore_count": int(wh),
            "therefore_balance": bal,
            "dist_js_dictated": round(float(D_ch[i, ref_idx["joseph_smith_dictated"]]), 3),
            "dist_js_holograph": round(float(D_ch[i, ref_idx["joseph_smith_holograph"]]), 3),
            "dist_pseudo_biblical": round(float(D_ch[i, ref_idx["pseudo_biblical"]]), 3),
            "dist_kjv": round(float(D_ch[i, ref_idx["kjv_1769"]]), 3),
            "dist_spalding": round(float(D_ch[i, ref_idx["spalding"]]), 3),
            "dist_rigdon": round(float(D_ch[i, ref_idx["rigdon_early"]]), 3),
            "dist_ethan_smith": round(float(D_ch[i, ref_idx["ethan_smith"]]), 3),
            "pc1": round(float(pc1[i]), 3),
        })
    return out


def _build_historical_nn_leaderboard(manifest_df: pd.DataFrame, exp04: dict) -> dict[str, Any]:
    """Creative B: Top 25 individual docs across the entire 578-doc corpus closest to Skousen (Pipeline B)."""
    incl = manifest_df[
        manifest_df["included_primary"]
        & (~manifest_df["author_class"].isin(["bom_skousen_earliest", "bom_1830"]))
        & (manifest_df["word_count"] >= 1500)
    ].copy()

    # Load Skousen controlled tokens directly from chunks_2000_controlled for exact consistency
    df_ctrl = pd.read_parquet(DERIVED_DIR / "chunks_2000_controlled.parquet")
    bom_toks = " ".join(df_ctrl[df_ctrl["author_class"] == "bom_skousen_earliest"]["tokens_str"].tolist()).split()

    # Also pull doc-level rare 4-gram overlap from exp04 if present
    reuse_docs = {
        r["doc_id"]: r["shared_per_10k_words"]
        for r in exp04.get("primary_results", {}).get("controlled", {}).get("rare_4gram_reuse", {}).get("top_25_docs", [])
    }

    # Build doc token lists (up to 60k words per huge doc for speed; all short/medium docs intact)
    docs_meta = []
    docs_toks = []
    for _, r in incl.iterrows():
        tf = PROCESSED_TEXTS_DIR / f"{r['doc_id']}.txt"
        if not tf.exists():
            continue
        toks = re.findall(r"[a-z]+", tf.read_text(encoding="utf-8", errors="ignore").lower())[:60000]
        if len(toks) < 1500:
            continue
        docs_meta.append(r)
        docs_toks.append(toks)

    # Fit MFW-200 on balanced sample (BoM + stratified corpus)
    sample_idx = np.linspace(0, len(docs_toks) - 1, min(160, len(docs_toks))).astype(int)
    vocab_src = [bom_toks[:60000]] + [docs_toks[i][:12000] for i in sample_idx]
    _, vocab_200 = build_mfw_matrix(vocab_src, n_mfw=200)

    X_docs, _ = build_mfw_matrix(docs_toks, vocab=vocab_200)
    X_bom, _ = build_mfw_matrix([bom_toks], vocab=vocab_200)

    # Standardize across the full historical document population (true Würzburg Delta!)
    mean = X_docs.mean(axis=0)
    std = np.where(X_docs.std(axis=0, ddof=1) == 0, 1e-12, X_docs.std(axis=0, ddof=1))
    U_docs = (X_docs - mean) / std
    U_docs /= np.where(np.linalg.norm(U_docs, axis=1, keepdims=True) == 0, 1e-12, np.linalg.norm(U_docs, axis=1, keepdims=True))
    u_bom = (X_bom[0] - mean) / std
    u_bom /= np.linalg.norm(u_bom) + 1e-12
    dists = np.clip(1.0 - (U_docs @ u_bom), 0.0, 2.0)

    # Compute exact rare 4-gram overlap only for top 40 nearest docs to keep runtime instant
    top_order = np.argsort(dists)
    rows = []
    bom_4g = set(zip(bom_toks, bom_toks[1:], bom_toks[2:], bom_toks[3:]))
    for rank_i, idx in enumerate(top_order[:len(top_order)]):
        r = docs_meta[idx]
        yr = int(r["year"]) if str(r["year"]).isdigit() else 0
        rows.append({
            "doc_id": r["doc_id"],
            "readable_title": _readable_doc_title(r["doc_id"], r["author"], yr),
            "author": r["author"],
            "author_class": r["author_class"],
            "group": r["group"],
            "year": yr,
            "word_count": int(r["word_count"]),
            "distance": round(float(dists[idx]), 4),
            "rare_4gram_per10k": reuse_docs.get(r["doc_id"]),
        })

    # Add rank & closest per major group
    top25 = []
    for i, item in enumerate(rows[:25]):
        top25.append({"rank": i + 1, **item})

    closest_by_group: dict[str, dict[str, Any]] = {}
    for item in rows:
        g = item["group"]
        if g not in closest_by_group:
            closest_by_group[g] = item

    # Closest doc from each 50-year historical era
    era_bins = [
        ("1500–1599 (Early EME)", 1500, 1599),
        ("1600–1649 (KJV Era)", 1600, 1649),
        ("1650–1699 (Late EME)", 1650, 1699),
        ("1700–1749 (Early 18c)", 1700, 1749),
        ("1750–1799 (Late 18c)", 1750, 1799),
        ("1800–1863 (19c Corpus)", 1800, 1875),
    ]
    era_leaders = []
    for label, y0, y1 in era_bins:
        hits = [x for x in rows if y0 <= x["year"] <= y1]
        if hits:
            era_leaders.append({"era": label, **hits[0]})

    return {
        "n_documents_scored": len(rows),
        "top_25": top25,
        "closest_by_group": closest_by_group,
        "closest_by_era": era_leaders,
    }


def _build_iconic_passages(pipe: str) -> list[dict[str, Any]]:
    """Creative C: Profile 7 iconic BoM sections on KJV %, which %, therefore %, nearest external neighbor, & ENSC."""
    key = "tokens_raw" if pipe == "raw" else "tokens_controlled"
    verses = []
    with (DERIVED_DIR / "bom_earliest_verses.jsonl").open("r", encoding="utf-8") as fp:
        for line in fp:
            verses.append(json.loads(line))

    df = pd.read_parquet(DERIVED_DIR / f"chunks_2000_{pipe}.parquet")
    ext_classes = [
        "spalding", "rigdon_early", "ethan_smith", "cowdery", "pratt", "phelps",
        "joseph_smith_holograph", "joseph_smith_dictated", "pseudo_biblical", "kjv_1769",
    ]
    ext_df = df[df["author_class"].isin(ext_classes)].copy()
    _, vocab_200 = build_mfw_matrix([s.split() for s in ext_df["tokens_str"]], n_mfw=200)
    X_ext, _ = build_mfw_matrix([s.split() for s in ext_df["tokens_str"]], vocab=vocab_200)
    y_ext = ext_df["author_class"].to_numpy()
    l_ext = ext_df["word_count"].to_numpy()

    cd = CosineDelta().fit(X_ext, y_ext)
    ensc = OpenSetENSC(threshold=0.5, alpha=0.05).fit(X_ext, y_ext, l_ext)
    ext_idx = {str(c): i for i, c in enumerate(cd.classes_)}

    out = []
    for pid, label, bslug, c0, c1 in ICONIC_PASSAGES:
        sub = [v for v in verses if v["book_slug"] == bslug and c0 <= int(v["chapter"]) <= c1]
        raw_w = sum(int(v["raw_word_count"]) for v in sub)
        kjv_w = sum(int(v["kjv_masked_word_count"]) for v in sub)
        ctrl_w = sum(int(v["controlled_word_count"]) for v in sub)
        toks = " ".join(v[key] for v in sub if v[key]).split()

        pr = extract_personal_relatives(toks, strict=True)["counts"]
        w_tot = sum(pr.values())
        w_pct = round(100.0 * pr["which"] / w_tot, 1) if w_tot > 0 else None

        th = sum(1 for t in toks if t == "therefore")
        wh = sum(1 for t in toks if t == "wherefore")
        th_pct = round(100.0 * th / (th + wh), 1) if (th + wh) > 0 else None

        Xp, _ = build_mfw_matrix([toks], vocab=vocab_200)
        Dp = cd.distance_to_centroids(Xp)[0]
        best_i = int(np.argmin(Dp))
        epred, _, _ = ensc.predict(Xp, np.array([max(len(toks), 100)]), multiplicity_adjust=True)

        out.append({
            "id": pid,
            "label": label,
            "book_slug": bslug,
            "chapter_range": f"{c0}–{c1}",
            "raw_words": raw_w,
            "controlled_words": ctrl_w,
            "kjv_pct": round(100.0 * kjv_w / max(raw_w, 1), 1),
            "personal_which_pct": w_pct,
            "personal_which_n": int(w_tot),
            "therefore_count": int(th),
            "wherefore_count": int(wh),
            "therefore_pct": th_pct,
            "closest_external_class": str(cd.classes_[best_i]),
            "closest_external_dist": round(float(Dp[best_i]), 3),
            "dist_kjv": round(float(Dp[ext_idx["kjv_1769"]]), 3),
            "dist_pseudo_biblical": round(float(Dp[ext_idx["pseudo_biblical"]]), 3),
            "dist_js_dictated": round(float(Dp[ext_idx["joseph_smith_dictated"]]), 3),
            "dist_spalding": round(float(Dp[ext_idx["spalding"]]), 3),
            "dist_rigdon": round(float(Dp[ext_idx["rigdon_early"]]), 3),
            "ensc_status": str(epred[0]),
            "ensc_is_unknown": bool(str(epred[0]) == UNKNOWN_LABEL),
        })
    return out


def run() -> None:
    print("=== Experiment 8: Suspect Verdict Matrix, Voice Distinctness & Creative Forensics ===")
    exp01 = _load_json_safe("exp01_jockers_vs_ensc.json")
    exp02 = _load_json_safe("exp02_personal_relatives.json")
    exp04 = _load_json_safe("exp04_open_set_attribution.json")

    with (PROCESSED_DIR / "corpus_manifest.csv").open("r", encoding="utf-8") as fp:
        m_rows = list(csv.DictReader(fp))
    manifest_df = pd.DataFrame(m_rows)
    manifest_df["word_count"] = pd.to_numeric(manifest_df["word_count"], errors="coerce").fillna(0).astype(int)
    manifest_df["ocr_error_rate"] = pd.to_numeric(manifest_df["ocr_error_rate"], errors="coerce").fillna(0.0)
    manifest_df["included_primary"] = manifest_df["included_primary"] == "True"

    res: dict[str, Any] = {}
    for pipe in ("raw", "controlled"):
        print(f"  Running Pipeline '{pipe}'...")
        core = _run_pipeline(pipe, exp01, exp02, exp04, manifest_df)
        core["genome_strip_239"] = _build_genome_strip_239(pipe)
        core["iconic_passages"] = _build_iconic_passages(pipe)
        res[pipe] = core
        v_lobo = core["voice_distinctness"]["lobo_eval"]
        print(
            f"    [Voices {pipe}] LOBO acc={v_lobo['lobo_accuracy']:.3f} "
            f"(chance={v_lobo['majority_chance_baseline']:.3f}, sil={core['voice_distinctness']['silhouette']:.3f})"
        )
        for row in core["suspect_plausibility_matrix"]:
            print(f"    [{row['verdict_band']:28s}] {row['author_class']:24s} d={row['cosine_delta_mfw200']} GI+PB={row['gi_score_with_pb']}")

    print("  Building 350-Year Historical Nearest-Neighbor Leaderboard (578-doc corpus)...")
    hist_nn = _build_historical_nn_leaderboard(manifest_df, exp04)
    print(f"    Scored {hist_nn['n_documents_scored']} docs; #1 = {hist_nn['top_25'][0]['readable_title']} (d={hist_nn['top_25'][0]['distance']})")

    res["historical_nearest_neighbors"] = hist_nn
    res["verdict_rules"] = {
        "REFERENCE_BASELINE": "KJV 1769 or Pseudo-Biblical register control corpora (explanatory baselines, not 19c authorship candidates).",
        "CLOSEST_PROXIMITY_CONFOUNDED": "GI (with PB controls) >= 0.60 on joseph_smith_dictated — closest statistical match, but confounded by shared dictation/revelation register and clerk mediation.",
        "REGISTER_CONFOUNDED": "GI (with PB controls) >= 0.60 (non-JS dictated), OR GI drops by >= 0.25 when pseudo-biblical controls are added while remaining >= 0.20.",
        "IMPLAUSIBLE": "MFW-200 Cosine Delta >= calibrated Federalist same-author p95 AND GI (with PB controls) < 0.35.",
        "WEAK_OR_CONFOUNDED": "Falls between calibrated thresholds; insufficient evidence for sole authorship.",
    }

    save_experiment_report(
        slug="exp08_verdicts_voices_creative",
        title="Experiment 8: Suspect Plausibility Verdicts, Internal Voice Distinctness & Creative Forensics",
        dataset_state={
            "primary_bom": "Skousen Earliest Text (2009) — Pipeline A (raw) & Pipeline B (controlled KJV+formula masked)",
            "signature_words_method": "Monroe et al. (2008) Log-Odds Ratio with Informative Dirichlet Prior (proper nouns excluded)",
            "voice_blocks": "6 major internal voices (Nephi, Jacob, Alma, Mormon, Moroni, God), ~1,600-word pure-metadata blocks",
            "historical_nn_min_words": 1500,
        },
        control_sanity={
            "controlled_yardsticks": res["controlled"]["calibration_yardsticks"],
            "voice_yardstick_lobo": res["controlled"]["voice_distinctness"]["yardstick_lobo"],
        },
        primary_results=res,
        falsification_confounders=[
            "Verdict bands apply strict, pre-specified calibrated thresholds; they measure statistical compatibility with sole-author text profiles, NOT direct proof of historical collaboration or supernatural origin.",
            "In internal voice distinctness, genre (sermon vs. war narrative vs. epistle) co-varies with claimed narrator — always read the 6x6 voice matrix alongside Experiment 5's partial R^2 and the Dickens Bleak House / Twain yardsticks.",
            "Monroe log-odds excludes BoM and 19c proper nouns to prioritize function/style words, but topical discourse words can still surface in shorter candidate corpora.",
        ],
    )


if __name__ == "__main__":
    run()
