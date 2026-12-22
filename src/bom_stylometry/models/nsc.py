"""Closed-set Nearest Shrunken Centroid (NSC) classifier.

STRICTLY FOR PHASE 2 REPLICATION OF JOCKERS ET AL. (2008) AND NEGATIVE-CONTROL
DEMONSTRATION OF CLOSED-SET FAILURE. NEVER use closed-set NSC posterior probabilities
for primary Book of Mormon authorship attribution.
"""
from __future__ import annotations

import numpy as np


class ClosedSetNSC:
    """Tibshirani et al. (2003) / Jockers et al. (2008) Nearest Shrunken Centroid."""

    def __init__(self, threshold: float = 0.0) -> None:
        self.threshold = threshold
        self.classes_: np.ndarray | None = None
        self.global_centroid_: np.ndarray | None = None
        self.pooled_sd_: np.ndarray | None = None
        self.s0_: float = 0.0
        self.shrunken_centroids_: np.ndarray | None = None
        self.priors_: np.ndarray | None = None

    def fit(self, X: np.ndarray, y: np.ndarray) -> "ClosedSetNSC":
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y)
        self.classes_ = np.unique(y)
        K = len(self.classes_)
        n, p = X.shape

        self.global_centroid_ = X.mean(axis=0)
        class_counts = np.zeros(K, dtype=np.float64)
        class_means = np.zeros((K, p), dtype=np.float64)
        ss_within = np.zeros(p, dtype=np.float64)

        for k, cls in enumerate(self.classes_):
            Xk = X[y == cls]
            class_counts[k] = Xk.shape[0]
            class_means[k] = Xk.mean(axis=0)
            ss_within += ((Xk - class_means[k]) ** 2).sum(axis=0)

        denom = max(n - K, 1)
        self.pooled_sd_ = np.sqrt(ss_within / denom)
        self.s0_ = float(np.median(self.pooled_sd_[self.pooled_sd_ > 0])) if np.any(self.pooled_sd_ > 0) else 1e-6
        self.priors_ = class_counts / n

        # Compute standardized centroid differences d_kj and apply soft thresholding
        self.shrunken_centroids_ = np.zeros((K, p), dtype=np.float64)
        for k in range(K):
            mk = np.sqrt(1.0 / class_counts[k] - 1.0 / n) if n > class_counts[k] else 1.0
            scale = mk * (self.pooled_sd_ + self.s0_)
            scale = np.where(scale == 0, 1e-12, scale)
            d_k = (class_means[k] - self.global_centroid_) / scale
            d_k_shrunk = np.sign(d_k) * np.maximum(np.abs(d_k) - self.threshold, 0.0)
            self.shrunken_centroids_[k] = self.global_centroid_ + scale * d_k_shrunk

        return self

    def discriminant_scores(self, X: np.ndarray) -> np.ndarray:
        """Compute closed-set NSC discriminant scores (smaller = closer)."""
        X = np.asarray(X, dtype=np.float64)
        denom = (self.pooled_sd_ + self.s0_) ** 2
        denom = np.where(denom == 0, 1e-12, denom)
        K = len(self.classes_)
        scores = np.zeros((X.shape[0], K), dtype=np.float64)
        for k in range(K):
            diff = (X - self.shrunken_centroids_[k]) ** 2 / denom
            scores[:, k] = diff.sum(axis=1) - 2.0 * np.log(self.priors_[k] + 1e-12)
        return scores

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        scores = self.discriminant_scores(X)
        # Softmax over -0.5 * score (closed set: ALWAYS sums to 1.0!)
        logits = -0.5 * scores
        logits -= logits.max(axis=1, keepdims=True)
        ex = np.exp(logits)
        return ex / ex.sum(axis=1, keepdims=True)

    def predict(self, X: np.ndarray) -> np.ndarray:
        scores = self.discriminant_scores(X)
        return self.classes_[np.argmin(scores, axis=1)]

    def fit_cv_threshold(self, X: np.ndarray, y: np.ndarray, grid: np.ndarray | None = None, n_splits: int = 5) -> float:
        """Select optimal shrinkage threshold via stratified CV."""
        from sklearn.model_selection import StratifiedKFold

        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y)
        if grid is None:
            grid = np.linspace(0.0, 4.0, 17)
        min_count = int(np.min([np.sum(y == c) for c in np.unique(y)]))
        k_folds = max(2, min(n_splits, min_count))
        skf = StratifiedKFold(n_splits=k_folds, shuffle=True, random_state=42)
        best_thr, best_acc = 0.0, -1.0
        for thr in grid:
            correct, total = 0, 0
            for tr, va in skf.split(X, y):
                clf = ClosedSetNSC(threshold=float(thr)).fit(X[tr], y[tr])
                preds = clf.predict(X[va])
                correct += int(np.sum(preds == y[va]))
                total += len(va)
            acc = correct / max(total, 1)
            if acc > best_acc or (acc == best_acc and thr > best_thr):
                best_acc = acc
                best_thr = float(thr)
        self.threshold = best_thr
        self.fit(X, y)
        return best_thr
