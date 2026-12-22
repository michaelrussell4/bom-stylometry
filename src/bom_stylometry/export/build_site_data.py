"""Export compact, verified JSON payloads for the Astro + React + ECharts static site.

Strictly exports aggregate statistics, PCA coordinates, and manifest metadata ONLY —
NEVER exports full copyrighted text of Royal Skousen's 'The Earliest Text'.
"""
from __future__ import annotations

import csv
import json
import shutil
from pathlib import Path
from typing import Any

from bom_stylometry.constants import DERIVED_DIR, PROCESSED_DIR, RESULTS_DIR, SITE_DATA_DIR


import math


def _sanitize_json(obj: Any) -> Any:
    if isinstance(obj, float):
        return obj if math.isfinite(obj) else None
    if isinstance(obj, dict):
        return {k: _sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sanitize_json(x) for x in obj]
    return obj


def build_site_data() -> None:
    SITE_DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Copy experiment result JSONs (sanitizing NaN/Inf -> null for strict JS/Vite JSON)
    exp_files = [
        "phase1_corpus_audit.json",
        "exp01_jockers_vs_ensc.json",
        "exp02_personal_relatives.json",
        "exp03_mosiah_priority.json",
        "exp04_open_set_attribution.json",
        "exp05_orthogonal_segmentation.json",
        "exp06_diachronic_dating.json",
        "exp07_adversarial_audit.json",
        "exp08_verdicts_voices_creative.json",
    ]
    for fn in exp_files:
        src = RESULTS_DIR / fn
        if src.exists():
            data = _sanitize_json(json.loads(src.read_text(encoding="utf-8")))
            out = SITE_DATA_DIR / fn
            out.write_text(json.dumps(data, indent=1, allow_nan=False), encoding="utf-8")
            print(f"  [Export] {fn} ({out.stat().st_size:,} bytes)")

    # 2. Export compact corpus manifest summary JSON for interactive /corpus table
    manifest_csv = PROCESSED_DIR / "corpus_manifest.csv"
    if manifest_csv.exists():
        with manifest_csv.open("r", encoding="utf-8") as fp:
            rows = list(csv.DictReader(fp))
        compact = [
            {
                "doc_id": r["doc_id"],
                "group": r["group"],
                "author": r["author"],
                "author_class": r["author_class"],
                "holograph": r["holograph_status"] == "True",
                "year": int(r["year"]) if r["year"].isdigit() else 0,
                "genre": r["genre"],
                "source_format": r["source_format"],
                "ocr_error_rate": float(r["ocr_error_rate"]),
                "word_count": int(r["word_count"]),
                "included": r["included_primary"] == "True",
                "exclusion_reason": r["exclusion_reason"],
            }
            for r in rows
        ]
        out = SITE_DATA_DIR / "corpus_manifest.json"
        out.write_text(json.dumps(compact, indent=1), encoding="utf-8")
        print(f"  [Export] corpus_manifest.json ({len(compact)} docs, {out.stat().st_size:,} bytes)")

    # 3. Export Skousen audit (stats only, NO copyrighted text)
    sk_audit = DERIVED_DIR / "skousen_earliest_audit.json"
    if sk_audit.exists():
        shutil.copy2(sk_audit, SITE_DATA_DIR / "skousen_earliest_audit.json")
        print(f"  [Export] skousen_earliest_audit.json")

    # 4. Export KJV masking summary stats (no copyrighted text)
    for fn in ("kjv_masked_spans_earliest.json", "kjv_masked_spans_1830.json"):
        p = DERIVED_DIR / fn
        if p.exists():
            shutil.copy2(p, SITE_DATA_DIR / fn)
            print(f"  [Export] {fn}")


if __name__ == "__main__":
    build_site_data()
