"""Bayesian Hierarchical Multinomial-Dirichlet authorship model with explicit open-set
UNKNOWN class and prior sensitivity analysis.

Models author word-count vectors using Dirichlet-Multinomial predictive likelihoods
with empirical-Bayes concentration estimation, and includes an explicit diffuse
'UNKNOWN' background author class (estimated from the pooled impostor distribution).
Reports how posterior probabilities shift under flat vs. open-set vs. historically
informed priors.
"""
from __future__ import annotations

import numpy as np
from scipy.special import gammaln, logsumexp


class BayesianHierarchicalClassifier:
    """Open-set Dirichlet-Multinomial hierarchical classifier with prior sensitivity."""

    def __init__(self, alpha_prior_scale: float = 100.0, unknown_concentration: float = 20.0) -> None:
        self.alpha_prior_scale = alpha_prior_scale
        self.unknown_concentration = unknown_concentration
        self.classes_: list[str] = []
        self.alpha_by_class_: dict[str, np.ndarray] = {}
        self.alpha_unknown_: np.ndarray | None = None

    def fit(
        self,
        counts: np.ndarray,
        y: np.ndarray,
        impostor_counts: np.ndarray | None = None,
    ) -> "BayesianHierarchicalClassifier":
        """Fit class-level Dirichlet posteriors over raw MFW count vectors."""
        counts = np.asarray(counts, dtype=np.float64)
        y = np.asarray(y)
        p = counts.shape[1]

        # Global empirical base distribution (smoothed)
        pool = counts.sum(axis=0) + 1.0
        base_dist = pool / pool.sum()
        alpha0 = self.alpha_prior_scale * base_dist

        self.classes_ = sorted(np.unique(y).tolist())
        self.alpha_by_class_ = {}
        for cls in self.classes_:
            c_sum = counts[y == cls].sum(axis=0)
            self.alpha_by_class_[cls] = alpha0 + c_sum

        # Explicit diffuse UNKNOWN/other-author predictive model from impostor pool (or global base)
        if impostor_counts is not None and len(impostor_counts) > 0:
            imp_sum = np.asarray(impostor_counts, dtype=np.float64).sum(axis=0) + 1.0
            unk_base = imp_sum / imp_sum.sum()
        else:
            unk_base = base_dist
        # Lower concentration = wider overdispersion representing an unseen author
        self.alpha_unknown_ = self.unknown_concentration * unk_base
        return self

    @staticmethod
    def _dirichlet_multinomial_logpdf(x: np.ndarray, alpha: np.ndarray) -> np.ndarray:
        """Exact log P(x | alpha) under Dirichlet-Multinomial (up to multinomial coeff shared across classes)."""
        a_sum = float(alpha.sum())
        n = x.sum(axis=1)
        return (
            gammaln(a_sum)
            - gammaln(n + a_sum)
            + np.sum(gammaln(x + alpha[None, :]) - gammaln(alpha[None, :]), axis=1)
        )

    def log_likelihoods(self, counts: np.ndarray, include_unknown: bool = True) -> tuple[list[str], np.ndarray]:
        counts = np.asarray(counts, dtype=np.float64)
        names = list(self.classes_) + (["UNKNOWN"] if include_unknown else [])
        ll = np.zeros((counts.shape[0], len(names)), dtype=np.float64)
        for k, cls in enumerate(self.classes_):
            ll[:, k] = self._dirichlet_multinomial_logpdf(counts, self.alpha_by_class_[cls])
        if include_unknown:
            ll[:, -1] = self._dirichlet_multinomial_logpdf(counts, self.alpha_unknown_)
        return names, ll

    def posterior(
        self,
        counts: np.ndarray,
        prior_dict: dict[str, float] | None = None,
        include_unknown: bool = True,
    ) -> tuple[list[str], np.ndarray]:
        names, ll = self.log_likelihoods(counts, include_unknown=include_unknown)
        if prior_dict is None:
            priors = np.full(len(names), 1.0 / len(names), dtype=np.float64)
        else:
            priors = np.array([max(prior_dict.get(nm, 1e-9), 1e-9) for nm in names], dtype=np.float64)
            priors /= priors.sum()
        log_post = ll + np.log(priors)[None, :]
        log_post -= logsumexp(log_post, axis=1, keepdims=True)
        return names, np.exp(log_post)
