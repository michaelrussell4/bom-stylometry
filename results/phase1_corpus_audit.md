# Phase 1 Corpus Engineering & Hygiene Audit

- **Cataloged documents:** 590
- **Included primary documents:** 578
- **Total included words:** 12,010,448
- **Primary BoM (Skousen *Earliest Text*):** 269,228 words (OCR OOV: 0.678%, delta vs. 1830: +0.34%)
- **Pipeline B KJV masked (Skousen):** 22,392 words (580 spans)
- **Pipeline B formula stripped (Skousen):** 1,116 occurrences (6,613 words)

## Corpus Summary by Group
| Group | Included / Total | Words | Max OOV Rate |
| --- | ---: | ---: | ---: |
| `candidate_19c` | 17 / 19 | 399,074 | 11.222% |
| `candidate_js` | 11 / 11 | 6,761 | 10.648% |
| `candidate_js_dictated` | 12 / 12 | 102,225 | 7.531% |
| `candidate_js_mixed` | 0 / 4 | 0 | 13.402% |
| `control_federalist` | 85 / 85 | 192,302 | 12.166% |
| `control_single_author_multivoice` | 2 / 2 | 354,792 | 8.182% |
| `control_twain_modern` | 2 / 2 | 269,345 | 7.506% |
| `control_twain_pastiche` | 1 / 1 | 71,266 | 5.276% |
| `diachronic_tcp` | 350 / 350 | 7,190,354 | 88.442% |
| `impostor` | 11 / 11 | 1,503,327 | 59.821% |
| `kjv_1769` | 64 / 66 | 791,597 | 0.000% |
| `primary_bom` | 1 / 1 | 269,228 | 0.373% |
| `pseudo_biblical` | 21 / 24 | 591,860 | 18.139% |
| `quarantined_periodical` | 0 / 1 | 0 | 6.954% |
| `sensitivity_bom` | 1 / 1 | 268,317 | 0.294% |

## Quarantined / Excluded Documents
| Doc ID | Group | Words | OOV | Reason |
| --- | --- | ---: | ---: | --- |
| `kjv_1769__kjv__1611__new_testament_2_john` | `kjv_1769` | 299 | 0.000% | too_short_under_300_words |
| `kjv_1769__kjv__1611__new_testament_3_john` | `kjv_1769` | 295 | 0.000% | too_short_under_300_words |
| `pseudo_biblical__pb_the_epistles_of_ignatius___1827__the_epistles_of_ignatius_and_polycarp_1827` | `pseudo_biblical` | 48,951 | 18.139% | ocr_oov_rate_0.181_gt_0.1 |
| `pseudo_biblical__oconnor__1822__chronicles_of_eri` | `pseudo_biblical` | 496 | 14.286% | ocr_oov_rate_0.143_gt_0.05 |
| `pseudo_biblical__white_richard__1863__new_gospel_of_peace` | `pseudo_biblical` | 60,709 | 8.775% | ocr_oov_rate_0.088_gt_0.05 |
| `candidate_js_mixed__joseph_smith__1832__history_circa_summer_1832_mixed` | `candidate_js_mixed` | 1,056 | 8.906% | mixed_hand_excluded_from_pure_holograph |
| `candidate_js_mixed__joseph_smith__1832__journal_1832_1834_mixed` | `candidate_js_mixed` | 1,667 | 8.013% | mixed_hand_excluded_from_pure_holograph |
| `candidate_js_mixed__joseph_smith__1832__letter_to_william_w_phelps_27_november_1832_mixed` | `candidate_js_mixed` | 374 | 13.402% | mixed_hand_excluded_from_pure_holograph |
| `candidate_js_mixed__joseph_smith__1832__letter_to_william_w_phelps_31_july_1832_mixed` | `candidate_js_mixed` | 352 | 8.560% | mixed_hand_excluded_from_pure_holograph |
| `candidate_19c__ethan_smith__1825__view_of_the_hebrews_1825` | `candidate_19c` | 104,514 | 10.504% | ocr_oov_rate_0.105_gt_0.05 |
| `candidate_19c__cowdery__1834__cowdery_letter_1_epub` | `candidate_19c` | 1,883 | 5.436% | duplicate_of_wikisource_signed |
| `quarantined_periodical__mixed_editors__1833__evening_and_morning_star_raw_ia` | `quarantined_periodical` | 14,582 | 6.954% | rule5_unattributed_periodical_and_severe_ia_ocr |
