"""Open-Set Extended Nearest Shrunken Centroid (ENSC) classifier.

Implements Schaalje, Fields, Roper, & Snow (2011), 'Extended Nearest Shrunken Centroid
Classification: A New Method for Open-Set Authorship Attribution of Texts of Varying Sizes',
Literary and Linguistic Computing 26(1): 71-88.

Uses the exact balanced Normal-Normal hierarchical marginal likelihood for the explicit
open-set 'UNKNOWN' ("Someone Else") hypothesis:
- Author-balanced class means mu_kj and global mean mu_0j = mean_k(mu_kj)
  (prevents a high-volume author like Pratt from dominating centroids/variances).
- Length-normalized within-class variance v_wij = v_wj / w_i (w_i = N_i / median_N).
- Between-author variance tau_j^2 = Var_k(shrunk_mu_kj), floored at 0.5 * v_wj.
- Explicit UNKNOWN marginal likelihood: N(mu_0j, v_wij + tau_j^2).
"""
from __future__ import annotations

import numpy as np
from scipy.special import logsumexp


UNKNOWN_LABEL = "UNKNOWN"


class OpenSetENSC:
    """Schaalje et al. (2011) Open-Set Extended Nearest Shrunken Centroid."""

    def __init__(self, threshold: float = 0.5, alpha: float = 0.05, min_prior_unknown: float = 0.15) -> None:
        self.threshold = threshold
        self.alpha = alpha
        self.min_prior_unknown = min_prior_unknown
        self.classes_: np.ndarray | None = None
        self.global_centroid_: np.ndarray | None = None
        self.within_var_: np.ndarray | None = None
        self.between_var_: np.ndarray | None = None
        self.s0_sq_: float = 1e-8
        self.shrunken_centroids_: np.ndarray | None = None
        self.class_counts_: np.ndarray | None = None
        self.active_mask_: np.ndarray | None = None
        self._mean_len: float = 2000.0

    def fit(
        self,
        X: np.ndarray,
        y: np.ndarray,
        doc_lengths: np.ndarray | None = None,
    ) -> "OpenSetENSC":
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y)
        n, p = X.shape
        if doc_lengths is None:
            doc_lengths = np.full(n, 2000.0, dtype=np.float64)
        else:
            doc_lengths = np.maximum(np.asarray(doc_lengths, dtype=np.float64), 50.0)

        self._mean_len = float(np.median(doc_lengths))
        weights = doc_lengths / self._mean_len

        self.classes_ = np.unique(y)
        K = len(self.classes_)
        self.class_counts_ = np.zeros(K, dtype=np.float64)
        class_means = np.zeros((K, p), dtype=np.float64)
        class_vars = []

        for k, cls in enumerate(self.classes_):
            mask = y == cls
            Xk = X[mask]
            wk = weights[mask]
            self.class_counts_[k] = Xk.shape[0]
            mk = np.average(Xk, axis=0, weights=wk)
            class_means[k] = mk
            if Xk.shape[0] > 1:
                vk = np.sum(wk[:, None] * (Xk - mk) ** 2, axis=0) / max(Xk.shape[0] - 1, 1)
                class_vars.append(vk)

        # Author-balanced global centroid (each author weighted equally!)
        self.global_centroid_ = class_means.mean(axis=0)
        if class_vars:
            balanced_var = np.mean(class_vars, axis=0)
        else:
            balanced_var = X.var(axis=0, ddof=1)
        pos_vars = balanced_var[balanced_var > 0]
        # Regularize using 25th quantile so discriminating low-variance function words remain sharp
        self.s0_sq_ = float(np.quantile(pos_vars, 0.25)) if len(pos_vars) else 1e-8
        v_w = balanced_var + self.s0_sq_
        self.within_var_ = v_w

        # Soft-threshold shrinkage toward author-balanced global centroid
        self.shrunken_centroids_ = np.zeros((K, p), dtype=np.float64)
        active = np.zeros(p, dtype=bool)
        for k, cls in enumerate(self.classes_):
            n_k = max(float(self.class_counts_[k]), 1.0)
            m_k = np.sqrt(max(1.0 / n_k - 1.0 / max(n, n_k + 1), 1e-4))
            sd_k = m_k * np.sqrt(v_w)
            d_k = (class_means[k] - self.global_centroid_) / sd_k
            d_shrunk = np.sign(d_k) * np.maximum(np.abs(d_k) - self.threshold, 0.0)
            active |= d_shrunk != 0
            self.shrunken_centroids_[k] = self.global_centroid_ + sd_k * d_shrunk

        if active.sum() < max(5, p // 4):
            active[:] = True
        self.active_mask_ = active

        # Between-author variance across shrunken centroids (floored at 0.5 * v_w)
        tau_sq = np.var(self.shrunken_centroids_, axis=0, ddof=1) if K > 1 else 0.5 * v_w
        self.between_var_ = np.maximum(tau_sq, 0.5 * v_w)
        return self

    def log_likelihoods(
        self,
        X: np.ndarray,
        doc_lengths: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Return (ll_known [n x K], ll_unknown [n])."""
        X = np.asarray(X, dtype=np.float64)
        n = X.shape[0]
        if doc_lengths is None:
            weights = np.ones(n, dtype=np.float64)
        else:
            weights = np.maximum(np.asarray(doc_lengths, dtype=np.float64), 50.0) / self._mean_len
        weights = np.clip(weights, 0.25, 4.0)

        act = self.active_mask_
        Xa = X[:, act]
        vw = self.within_var_[act]
        tau = self.between_var_[act]
        mu0 = self.global_centroid_[act]
        K = len(self.classes_)

        # Length-adjusted within-class variance per query: v_wij = v_wj / w_i
        vw_i = vw[None, :] / weights[:, None]
        vunk_i = vw_i + tau[None, :]
        two_pi = 2.0 * np.pi

        ll_known = np.zeros((n, K), dtype=np.float64)
        for k in range(K):
            muk = self.shrunken_centroids_[k][act]
            ll_known[:, k] = -0.5 * np.sum(
                np.log(two_pi * vw_i) + ((Xa - muk[None, :]) ** 2) / vw_i,
                axis=1,
            )

        ll_unk = -0.5 * np.sum(
            np.log(two_pi * vunk_i) + ((Xa - mu0[None, :]) ** 2) / vunk_i,
            axis=1,
        )
        return ll_known, ll_unk

    def predict_proba_open(
        self,
        X: np.ndarray,
        doc_lengths: np.ndarray | None = None,
    ) -> tuple[list[str], np.ndarray]:
        """Compute posterior probabilities across K candidates + explicit UNKNOWN class."""
        ll_known, ll_unk = self.log_likelihoods(X, doc_lengths=doc_lengths)
        names = [str(c) for c in self.classes_] + [UNKNOWN_LABEL]
        lls = np.column_stack([ll_known, ll_unk])
        # Equal prior across K known authors + UNKNOWN (Schaalje et al. 2011 neutral open-set prior)
        p_unk = max(self.min_prior_unknown, 1.0 / (len(self.classes_) + 1))
        p_k = (1.0 - p_unk) / len(self.classes_)
        log_priors = np.array([np.log(p_k)] * len(self.classes_) + [np.log(p_unk)])
        log_post = lls + log_priors[None, :]
        log_post -= logsumexp(log_post, axis=1, keepdims=True)
        return names, np.exp(log_post)

    def distances(self, X: np.ndarray, doc_lengths: np.ndarray | None = None) -> np.ndarray:
        """Return length-normalized standardized squared distances to each class centroid."""
        X = np.asarray(X, dtype=np.float64)
        n = X.shape[0]
        if doc_lengths is None:
            weights = np.ones(n, dtype=np.float64)
        else:
            weights = np.clip(np.maximum(np.asarray(doc_lengths, dtype=np.float64), 50.0) / self._mean_len, 0.25, 4.0)
        act = self.active_mask_
        Xa = X[:, act]
        vw = self.within_var_[act]
        K = len(self.classes_)
        dists = np.zeros((n, K), dtype=np.float64)
        for k in range(K):
            muk = self.shrunken_centroids_[k][act]
            dists[:, k] = np.sum(((Xa - muk[None, :]) ** 2) / vw[None, :], axis=1) * weights
        return dists

    def predict(
        self,
        X: np.ndarray,
        doc_lengths: np.ndarray | None = None,
        multiplicity_adjust: bool = True,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Predict candidate class or UNKNOWN using exact open-set marginal posterior.

        Returns (predicted_labels, min_distances, best_known_posteriors).
        """
        names, post = self.predict_proba_open(X, doc_lengths=doc_lengths)
        dists = self.distances(X, doc_lengths=doc_lengths)
        n = X.shape[0]
        best_dist = dists.min(axis=1)
        best_all_idx = np.argmax(post, axis=1)
        best_known_prob = post[:, :-1].max(axis=1)
        unk_idx = len(names) - 1

        labels = np.empty(n, dtype=object)
        for i in range(n):
            if best_all_idx[i] == unk_idx:
                labels[i] = UNKNOWN_LABEL
            else:
                labels[i] = names[best_all_idx[i]]
        return labels, best_dist, best_known_prob
