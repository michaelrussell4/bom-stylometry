"""Shared 4-part experiment report writer and feature matrix builders."""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from bom_stylometry.clean.tokenizer import char_ngrams_zero_punct
from bom_stylometry.constants import RESULTS_DIR


def save_experiment_report(
    slug: str,
    title: str,
    dataset_state: dict[str, Any],
    control_sanity: dict[str, Any],
    primary_results: dict[str, Any],
    falsification_confounders: list[str],
    extra: dict[str, Any] | None = None,
) -> tuple[Path, Path]:
    """Save structured JSON and standardized 4-part Markdown lab report."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    payload: dict[str, Any] = {
        "slug": slug,
        "title": title,
        "dataset_and_preprocessing_state": dataset_state,
        "control_group_sanity_check": control_sanity,
        "primary_results": primary_results,
        "falsification_and_confounders": falsification_confounders,
    }
    if extra:
        payload.update(extra)

    json_path = RESULTS_DIR / f"{slug}.json"
    md_path = RESULTS_DIR / f"{slug}.md"
    json_path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")

    lines = [
        f"# {title}",
        "",
        "## 1. Exact Dataset & Preprocessing State",
        "```json",
        json.dumps(dataset_state, indent=2, default=str),
        "```",
        "",
        "## 2. Control-Group Sanity Check",
        "```json",
        json.dumps(control_sanity, indent=2, default=str),
        "```",
        "",
        "## 3. Primary Results",
        "```json",
        json.dumps(primary_results, indent=2, default=str),
        "```",
        "",
        "## 4. Falsification & Confounders",
    ]
    for item in falsification_confounders:
        lines.append(f"- {item}")
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  [Report] Saved {json_path.name} and {md_path.name}")
    return json_path, md_path


def build_mfw_matrix(
    token_lists: list[list[str]],
    n_mfw: int = 100,
    vocab: list[str] | None = None,
    return_counts: bool = False,
) -> tuple[np.ndarray, list[str]]:
    """Build relative-frequency (or raw count) matrix over top-N Most Frequent Words."""
    if vocab is None:
        total: Counter[str] = Counter()
        for toks in token_lists:
            total.update(toks)
        vocab = [w for w, _ in total.most_common(n_mfw)]
    v_idx = {w: i for i, w in enumerate(vocab)}
    X = np.zeros((len(token_lists), len(vocab)), dtype=np.float64)
    for r, toks in enumerate(token_lists):
        c = Counter(toks)
        for w, cnt in c.items():
            idx = v_idx.get(w)
            if idx is not None:
                X[r, idx] = cnt
        if not return_counts:
            denom = max(len(toks), 1)
            X[r, :] /= denom
    return X, vocab


def build_char_ngram_matrix(
    token_lists: list[list[str]],
    n: int = 4,
    max_features: int = 500,
    vocab: list[str] | None = None,
) -> tuple[np.ndarray, list[str]]:
    """Build relative-frequency matrix over top character n-grams (strictly zero-punct)."""
    counters = [char_ngrams_zero_punct(toks, n) for toks in token_lists]
    if vocab is None:
        total: Counter[str] = Counter()
        for c in counters:
            total.update(c)
        vocab = [g for g, _ in total.most_common(max_features)]
    v_idx = {g: i for i, g in enumerate(vocab)}
    X = np.zeros((len(token_lists), len(vocab)), dtype=np.float64)
    for r, c in enumerate(counters):
        denom = max(sum(c.values()), 1)
        for g, cnt in c.items():
            idx = v_idx.get(g)
            if idx is not None:
                X[r, idx] = cnt / denom
    return X, vocab
