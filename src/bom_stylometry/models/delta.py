"""Burrows' Cosine Delta (Würzburg Delta) with empirical open-set outlier rejection.

Implements Evert et al. (2017) Würzburg / Cosine Delta:
1. Convert feature frequencies to corpus-standardized z-scores.
2. L2-normalize each vector and compute cosine distance: d = 1 - cos(u, v).
3. Calibrate an empirical open-set rejection threshold from intra-author vs.
   inter-author distances on the training set.
"""
from __future__ import annotations

import numpy as np


class CosineDelta:
    """Würzburg / Burrows' Cosine Delta authorship verifier."""

    def __init__(self) -> None:
        self.mean_: np.ndarray | None = None
        self.std_: np.ndarray | None = None
        self.classes_: np.ndarray | None = None
        self.centroids_: np.ndarray | None = None
        self.intra_p95_: dict[str, float] = {}
        self.global_cutoff_: float = 0.85

    def _transform_norm(self, X: np.ndarray) -> np.ndarray:
        Z = (X - self.mean_) / self.std_
        norms = np.linalg.norm(Z, axis=1, keepdims=True)
        norms = np.where(norms == 0, 1e-12, norms)
        return Z / norms

    def fit(
        self,
        X: np.ndarray,
        y: np.ndarray,
        rejection_quantile: float = 0.95,
        background_X: np.ndarray | None = None,
        cutoff_margin: float = 1.12,
    ) -> "CosineDelta":
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y)
        Z_src = X if background_X is None else np.asarray(background_X, dtype=np.float64)
        self.mean_ = Z_src.mean(axis=0)
        std = Z_src.std(axis=0, ddof=1) if Z_src.shape[0] > 1 else np.ones(Z_src.shape[1])
        self.std_ = np.where(std == 0, 1e-12, std)

        U = self._transform_norm(X)
        self.classes_ = np.unique(y)
        self.centroids_ = np.zeros((len(self.classes_), X.shape[1]), dtype=np.float64)
        all_intra: list[float] = []
        for k, cls in enumerate(self.classes_):
            Uk = U[y == cls]
            c = Uk.mean(axis=0)
            cn = np.linalg.norm(c)
            self.centroids_[k] = c / (cn if cn > 0 else 1e-12)
            d_intra = 1.0 - (Uk @ self.centroids_[k])
            self.intra_p95_[str(cls)] = float(np.quantile(d_intra, rejection_quantile))
            all_intra.extend(d_intra.tolist())

        # Global open-set cutoff anchored at upper quantile of intra-author distances + small margin
        if all_intra:
            self.global_cutoff_ = float(np.quantile(all_intra, rejection_quantile)) * cutoff_margin
        return self

    def pairwise_distances(self, X_a: np.ndarray, X_b: np.ndarray | None = None) -> np.ndarray:
        Ua = self._transform_norm(np.asarray(X_a, dtype=np.float64))
        Ub = Ua if X_b is None else self._transform_norm(np.asarray(X_b, dtype=np.float64))
        return np.clip(1.0 - (Ua @ Ub.T), 0.0, 2.0)

    def distance_to_centroids(self, X: np.ndarray) -> np.ndarray:
        U = self._transform_norm(np.asarray(X, dtype=np.float64))
        return np.clip(1.0 - (U @ self.centroids_.T), 0.0, 2.0)

    def predict(self, X: np.ndarray, use_open_set: bool = True) -> tuple[np.ndarray, np.ndarray]:
        D = self.distance_to_centroids(X)
        best_idx = np.argmin(D, axis=1)
        best_dist = D[np.arange(len(X)), best_idx]
        labels = np.empty(len(X), dtype=object)
        for i in range(len(X)):
            cls = self.classes_[best_idx[i]]
            if use_open_set and best_dist[i] > self.global_cutoff_:
                labels[i] = "UNKNOWN"
            else:
                labels[i] = cls
        return labels, best_dist
