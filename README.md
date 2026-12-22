# Book of Mormon Forensic Stylometry Lab (v2)

An independent, reproducible computational stylometry and forensic authorship investigation of Royal Skousen's *The Earliest Text* (2009), built from scratch around strict open-set verification and six non-negotiable data hygiene rules.

**Live interactive site:** https://michaelrussell4.github.io/bom-stylometry/

## Key Design Principles

1. **Primary Text Locked:** Royal Skousen's *The Earliest Text* (2009, kept strictly local & gitignored; never committed), with the 1830 first edition as a secondary sensitivity check. Modern 1981/2013 LDS editions are banned in code.
2. **Zero Punctuation Features:** Lowercase ASCII `[a-z]+` tokenization only — zero sentence-length, clause-length, or punctuation-based features.
3. **Dual Parallel Pipelines:** Every experiment runs on both **Pipeline A (Raw)** and **Pipeline B (Controlled: 1769 Blayney KJV spans + *it came to pass* formulas masked)**.
4. **Strict Scribe Isolation:** `joseph_smith_holograph` contains only verified sole-scribe 1829–1839 Joseph Smith Papers pages (`6,761` words); clerk-dictated texts and D&C 1–108 (`102,225` words) live in a separate class.
5. **Signed Periodical Bylines Only:** Wholesale unattributed periodicals are quarantined. Early Sidney Rigdon (`1835–1838`, `~15.5k` words across 5 signed docs) and W. W. Phelps (`1834–1836`, `~18.6k` words) contain strictly signed letters/orations.
6. **OCR Cleaning & Audit:** Long-s (`ſ → s`), ligature repairs, running-header stripping, and per-document OOV anomaly logging (`6/6` automated hygiene checks passing in `tests/test_hygiene.py`).

## Site Structure (v2 Dark Forensic Lab)

- **`/` — The Bottom Line:** Four plain-English answer cards, Suspect Plausibility Scorecard with calibrated thresholds, and the 350-Year Historical Nearest-Neighbor Leaderboard (`1500–1863`).
- **`/suspects` — Suspect Inspector:** Interactive 6-test suspect profile, Monroe et al. (2008) log-odds signature word duels, pseudo-biblical register stress test (GI without vs. with PB controls), interactive 2D PCA with presets, and Bayesian `P(UNKNOWN)` prior sensitivity slider.
- **`/voices` — Internal Voices & Stylometric Genome:** Flagship 239-chapter Stylometric Genome Strip (toggle 1829 Dictation vs. Canonical order and metric overlays), 6×6 Voice Distinctness heatmap, Leave-One-Block-Out confusion matrix, *Federalist* / *Bleak House* / *Twain* calibration yardsticks, Iconic Passages explorer, and Diachronic EME 1500–1855 perplexity curve.
- **`/methodology` — Methodology & Audit Hub:** Protocol & hygiene tests, V1 → V2 bug-fix audit log, published baseline replications (Jockers 2008, Carmack 2021, Metcalfe 1993), adversarial self-audit (`char_3/4/5` concordance, chunk stability, Skousen vs. 1830, dictation shift, OCR correlation, LODO jackknife), and searchable corpus manifest.

## Reproducing Locally

```powershell
# Python 3.12 environment (.venv)
.\.venv\Scripts\pytest.exe -v tests/test_hygiene.py
.\.venv\Scripts\python.exe -m bom_stylometry.experiments.exp01_jockers_vs_ensc
.\.venv\Scripts\python.exe -m bom_stylometry.experiments.exp04_open_set_attribution
.\.venv\Scripts\python.exe -m bom_stylometry.experiments.exp07_adversarial_audit
.\.venv\Scripts\python.exe -m bom_stylometry.experiments.exp08_verdicts_voices_creative
.\.venv\Scripts\python.exe -m bom_stylometry.export.build_site_data

# Static site (Astro 5 + React 19 + Tailwind + ECharts)
Set-Location site
npm run build
```

## Copyright & Privacy Note

No copyrighted text of Royal Skousen's *The Earliest Text*, raw PDFs/EPUBs, or full derived text files are committed or deployed. The repository and GitHub Pages site contain only code, aggregate statistics, PCA coordinates, and manifest metadata.
