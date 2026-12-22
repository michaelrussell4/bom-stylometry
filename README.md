# Book of Mormon Stylometry Lab

An independent, reproducible, open-set computational stylometry and forensic linguistics investigation of the Book of Mormon — built from scratch to enforce the six core data hygiene constraints missed by prior studies (1980–2025).

**Live Interactive Report:** [https://michaelrussell4.github.io/bom-stylometry/](https://michaelrussell4.github.io/bom-stylometry/)

## Protocol & Non-Negotiable Data Hygiene Rules

1. **Primary Text:** Royal Skousen's *The Earliest Text* (2009) — extracted locally via WinRT OCR (`0.678%` OOV rate, `99.62%` canonical verse alignment across all 239 chapters; kept strictly gitignored for copyright compliance). Secondary sensitivity check uses the **1830 First Edition** (BYU OpenScripture). Modern standardized LDS editions (1981/2013) are explicitly banned by code guards and `pytest`.
2. **Zero Punctuation Features:** All punctuation, digits, and sentence boundaries are stripped prior to tokenization (`[a-z]+`). Sentence/clause-length features are banned.
3. **Dual Parallel Pipelines:**
   - **Pipeline A (Raw):** Punctuation stripped, case normalized.
   - **Pipeline B (Controlled):** Extended quotations aligned against the **1769 Blayney KJV** (`22,392` words / `580` spans masked) AND boilerplate formulas (*and/for/wherefore/now/behold/but it came to pass [that]*) stripped (`1,116` occurrences, `0` remaining).
4. **Strict Scribe Isolation:** `joseph_smith_holograph` contains *only* verified 1829–1839 sole-scribe pages from the Joseph Smith Papers (`scribes == ["Joseph Smith Jr."]`). Clerk-dictated letters and D&C 1–108 are isolated in `joseph_smith_dictated`.
5. **Periodical Bylines & Rigdon Split:** Signed bylines only (Cowdery Letters I–VIII, Rigdon 1838 Oration, signed Phelps *Messenger & Advocate* letters). Unattributed periodicals (`Evening and Morning Star` IA scan) are quarantined.
6. **OCR Cleaning & Logging:** Unicode ligature expansion, long-s (`ſ`→`s`) normalization, dictionary-verified legacy OCR `f`→`s` repair, end-of-line hyphenation repair, and per-document OOV rate auditing.

## Repository Layout

```text
bom-stylometry/
├── src/bom_stylometry/
│   ├── clean/          # Zero-punctuation tokenizer & OCR cleaning pipeline
│   ├── kjv_mask/       # 1769 Blayney KJV aligner & formula masker
│   ├── ingest/         # Skousen OCR, JSP per-page scraper, TCP/Gutenberg/SWC fetchers
│   ├── models/         # NSC, Open-Set ENSC, Cosine Delta, General Impostors, Bayesian, EME syntax, Diachronic LM
│   ├── experiments/    # exp01..exp07 (Phases 2-4)
│   └── export/         # Generates compact JSON datasets for the static site
├── tests/              # Automated data hygiene guardrails (pytest)
├── data/processed/     # Tracked corpus manifest CSV & OCR audit JSON (NO raw/copyrighted texts)
├── results/            # Versioned JSON + 4-part Markdown experiment reports
└── site/               # Astro + React + Tailwind + ECharts interactive research site
```

## Experiments

| Phase | Script | Description |
| --- | --- | --- |
| Phase 1 | `write_phase1_audit.py` + `tests/test_hygiene.py` | 578 included docs, **12.01M words**, 6/6 hygiene tests passing |
| Phase 2 | `exp01_jockers_vs_ensc.py` | Stanford Jockers (2008) closed NSC replication + negative-control failure demo vs. Schaalje (2011) open-set ENSC |
| Phase 2 | `exp02_personal_relatives.py` | Carmack (2021) personal relative pronoun chi-square comparison across BoM, KJV, TCP 1500–1799, JS, & pseudo-biblical controls |
| Phase 2 | `exp03_mosiah_priority.py` | Metcalfe (1993) *Mosiah*-priority chronological lexical drift (`therefore` vs. `wherefore` + 12 pairs, 10k permutation tests) |
| Phase 3 | `exp04_open_set_attribution.py` | General Impostors, Cosine Delta, Bayesian prior sensitivity, PCA 2D space & rare 4-gram reuse (with/without pseudo-biblical controls) |
| Phase 3 | `exp05_orthogonal_segmentation.py` | Orthogonal partial R² variance partitioning: Claimed Narrator vs. Dictation Window vs. Genre (vs. *Federalist*, *Bleak House*, *Twain*) |
| Phase 3 | `exp06_diachronic_dating.py` | Matched-budget Witten-Bell word 3-gram LM perplexity curves across 15 EEBO/ECCO/Evans-TCP bins (1500–1799) + EME syntax profiles |
| Phase 4 | `exp07_adversarial_audit.py` | Chunk stability (1k/2k/5k), feature concordance, Skousen vs. 1830 edition check, dictation shift, OCR correlation & LODO jackknife |

## Reproducing Locally

```bash
uv sync
uv run pytest -v tests/test_hygiene.py
uv run python -m bom_stylometry.export.build_site_data
cd site && npm ci && npm run build
```

> **Copyright Note:** Raw downloaded books, PDFs, EPUBs, and the full extracted text of Royal Skousen's *The Earliest Text* are strictly `.gitignore`d and never committed to this repository. Only open-source analysis code, metadata manifests, aggregate statistics, and visualizations are published.
