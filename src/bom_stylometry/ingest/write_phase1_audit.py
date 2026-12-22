"""Generate Phase 1 Corpus Audit Report (JSON + Markdown)."""
from __future__ import annotations

import csv
import json
from collections import Counter
from typing import Any

from bom_stylometry.constants import DERIVED_DIR, PROCESSED_DIR, RESULTS_DIR


def run() -> None:
    manifest_csv = PROCESSED_DIR / "corpus_manifest.csv"
    with manifest_csv.open("r", encoding="utf-8") as fp:
        rows = list(csv.DictReader(fp))

    by_group: dict[str, dict[str, Any]] = {}
    by_class: dict[str, dict[str, Any]] = {}
    quarantined = []

    for r in rows:
        g = r["group"]
        c = r["author_class"]
        wc = int(r["word_count"])
        incl = r["included_primary"] == "True"
        oov = float(r["ocr_error_rate"])

        bg = by_group.setdefault(g, {"docs_total": 0, "docs_included": 0, "words_included": 0, "max_oov": 0.0})
        bg["docs_total"] += 1
        bg["max_oov"] = max(bg["max_oov"], oov)
        if incl:
            bg["docs_included"] += 1
            bg["words_included"] += wc

        bc = by_class.setdefault(c, {"docs_included": 0, "words_included": 0, "mean_oov": []})
        if incl:
            bc["docs_included"] += 1
            bc["words_included"] += wc
            bc["mean_oov"].append(oov)
        else:
            quarantined.append({
                "doc_id": r["doc_id"],
                "group": g,
                "word_count": wc,
                "ocr_error_rate": oov,
                "reason": r["exclusion_reason"],
            })

    for c, st in by_class.items():
        vals = st["mean_oov"]
        st["mean_oov"] = round(sum(vals) / len(vals), 5) if vals else 0.0

    sk_audit = json.loads((DERIVED_DIR / "skousen_earliest_audit.json").read_text(encoding="utf-8"))
    sk_mask = json.loads((DERIVED_DIR / "kjv_masked_spans_earliest.json").read_text(encoding="utf-8"))
    e30_mask = json.loads((DERIVED_DIR / "kjv_masked_spans_1830.json").read_text(encoding="utf-8"))
    pooled_src = json.loads((DERIVED_DIR / "pooled_class_sources.json").read_text(encoding="utf-8"))

    import pandas as pd
    chunk_counts = {}
    for sz in (1000, 2000, 5000):
        for pipe in ("raw", "controlled"):
            df = pd.read_parquet(DERIVED_DIR / f"chunks_{sz}_{pipe}.parquet")
            chunk_counts[f"{sz}_{pipe}"] = len(df)

    total_incl_docs = sum(v["docs_included"] for v in by_group.values())
    total_incl_words = sum(v["words_included"] for v in by_group.values())

    report = {
        "total_docs_cataloged": len(rows),
        "total_docs_included": total_incl_docs,
        "total_words_included": total_incl_words,
        "by_group": by_group,
        "by_author_class": dict(sorted(by_class.items())),
        "quarantined_or_excluded": quarantined,
        "skousen_earliest_text_audit": {
            "skousen_total_words": sk_audit["skousen_total_words"],
            "ed1830_total_words": sk_audit["ed1830_total_words"],
            "word_count_delta_pct": sk_audit["word_count_delta_pct"],
            "ocr_oov_rate": sk_audit["ocr_metrics"]["oov_rate"],
            "ligature_repairs": sk_audit["ocr_metrics"].get("skousen_ligature_repairs", {}),
        },
        "kjv_masking_summary": {
            "skousen_earliest": {k: v for k, v in sk_mask.items() if k != "top_25_spans"},
            "ed_1830": {k: v for k, v in e30_mask.items() if k != "top_25_spans"},
        },
        "chunk_counts": chunk_counts,
        "pooled_short_classes": {k: len(v) for k, v in pooled_src.items()},
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / "phase1_corpus_audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    md = [
        "# Phase 1 Corpus Engineering & Hygiene Audit",
        "",
        f"- **Cataloged documents:** {len(rows):,}",
        f"- **Included primary documents:** {total_incl_docs:,}",
        f"- **Total included words:** {total_incl_words:,}",
        f"- **Primary BoM (Skousen *Earliest Text*):** {sk_audit['skousen_total_words']:,} words (OCR OOV: {sk_audit['ocr_metrics']['oov_rate']:.3%}, delta vs. 1830: {sk_audit['word_count_delta_pct']:+.2f}%)",
        f"- **Pipeline B KJV masked (Skousen):** {sk_mask['kjv_masked_words']:,} words ({sk_mask['kjv_spans_count']} spans)",
        f"- **Pipeline B formula stripped (Skousen):** {sk_mask['formula_occurrences']:,} occurrences ({sk_mask['formula_removed_words']:,} words)",
        "",
        "## Corpus Summary by Group",
        "| Group | Included / Total | Words | Max OOV Rate |",
        "| --- | ---: | ---: | ---: |",
    ]
    for g, st in sorted(by_group.items()):
        md.append(f"| `{g}` | {st['docs_included']} / {st['docs_total']} | {st['words_included']:,} | {st['max_oov']:.3%} |")
    md += [
        "",
        "## Quarantined / Excluded Documents",
        "| Doc ID | Group | Words | OOV | Reason |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    for q in quarantined[:40]:
        md.append(f"| `{q['doc_id']}` | `{q['group']}` | {q['word_count']:,} | {q['ocr_error_rate']:.3%} | {q['reason']} |")
    (RESULTS_DIR / "phase1_corpus_audit.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"  [Audit] Saved phase1_corpus_audit.json & .md ({total_incl_docs} incl docs, {total_incl_words:,} words)")


if __name__ == "__main__":
    run()
