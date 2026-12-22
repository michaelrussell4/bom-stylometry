"""General Impostors (GI) open-set authorship verification method.

Implements Koppel & Winter (2014), 'Determining if Two Documents Are Written by
the Same Author', JASIST 65(1): 178-187 — using random feature-subspace sampling
against an impostor pool and MinMax (Ruzicka) or Cosine Delta similarity.

Output GI score in [0, 1] = fraction of random iterations in which candidate A is
strictly closer to query document Q than ALL sampled impostors.
"""
from __future__ import annotations

import numpy as np


def _minmax_sim(vec: np.ndarray, mat: np.ndarray) -> np.ndarray:
    """Ruzicka / MinMax similarity between 1D vec and rows of 2D mat."""
    mins = np.minimum(mat, vec[None, :]).sum(axis=1)
    maxs = np.maximum(mat, vec[None, :]).sum(axis=1)
    return np.where(maxs > 0, mins / maxs, 0.0)


def general_impostors_score(
    query: np.ndarray,
    candidate_samples: np.ndarray,
    impostor_samples: np.ndarray,
    n_iterations: int = 100,
    feature_frac: float = 0.5,
    n_impostors_per_iter: int = 10,
    metric: str = "cosine_delta",
    rng: np.random.Generator | None = None,
    global_mean: np.ndarray | None = None,
    global_std: np.ndarray | None = None,
) -> float:
    """Compute GI verification score in [0, 1] for (query, candidate) against impostors."""
    if rng is None:
        rng = np.random.default_rng(42)

    q = np.asarray(query, dtype=np.float64)
    cand = np.asarray(candidate_samples, dtype=np.float64)
    imp = np.asarray(impostor_samples, dtype=np.float64)
    if cand.ndim == 1:
        cand = cand[None, :]
    if imp.ndim == 1:
        imp = imp[None, :]

    p = q.shape[0]
    k_feat = max(10, int(round(p * feature_frac)))
    k_imp = min(n_impostors_per_iter, imp.shape[0])
    if k_imp == 0:
        return 1.0

    # Pre-standardize if using cosine_delta
    if metric == "cosine_delta":
        if global_mean is None or global_std is None:
            stacked = np.vstack([q[None, :], cand, imp])
            global_mean = stacked.mean(axis=0)
            global_std = np.where(stacked.std(axis=0) == 0, 1e-12, stacked.std(axis=0))
        q_s = (q - global_mean) / global_std
        cand_s = (cand - global_mean) / global_std
        imp_s = (imp - global_mean) / global_std
    else:
        q_s, cand_s, imp_s = q, cand, imp

    wins = 0
    for _ in range(n_iterations):
        f_idx = rng.choice(p, size=k_feat, replace=False)
        c_idx = int(rng.integers(0, cand_s.shape[0]))
        i_idx = rng.choice(imp_s.shape[0], size=k_imp, replace=False)

        qf = q_s[f_idx]
        cf = cand_s[c_idx, f_idx]
        imf = imp_s[i_idx][:, f_idx]

        if metric == "cosine_delta":
            q_norm = np.linalg.norm(qf) + 1e-12
            c_norm = np.linalg.norm(cf) + 1e-12
            i_norms = np.linalg.norm(imf, axis=1) + 1e-12
            sim_c = float((qf @ cf) / (q_norm * c_norm))
            sim_imp = float(np.max((imf @ qf) / (i_norms * q_norm)))
        else:
            sim_c = float(_minmax_sim(qf, cf[None, :])[0])
            sim_imp = float(np.max(_minmax_sim(qf, imf)))

        if sim_c > sim_imp:
            wins += 1

    return wins / n_iterations
