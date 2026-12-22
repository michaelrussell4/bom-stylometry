# Experiment 7: Adversarial Self-Audit, Stability & Confounder Diagnostics

## 1. Exact Dataset & Preprocessing State
```json
{
  "chunk_sizes_tested": [
    1000,
    2000,
    5000
  ],
  "features_tested": [
    "MFW-50",
    "MFW-100",
    "MFW-200",
    "MFW-300",
    "Char-3",
    "Char-4",
    "Char-5",
    "Drop-Top-5",
    "Drop-Top-15"
  ],
  "editions_compared": [
    "Skousen Earliest Text (2009)",
    "1830 First Edition (OpenScripture)"
  ],
  "pipeline_default": "Pipeline B (KJV + Formula Masked)"
}
```

## 2. Control-Group Sanity Check
```json
{
  "exp01_jockers_vs_ensc": {
    "raw": {
      "federalist_heldout_n_chunks": 19,
      "federalist_closed_nsc_accuracy": 1.0,
      "federalist_open_ensc_accuracy_all": 0.8947,
      "federalist_open_ensc_false_reject_rate": 0.1053,
      "closed_set_nsc_negative_control_failure": {
        "fed_madison": {
          "n_chunks": 15,
          "forced_assignments": {
            "ethan_smith": 12,
            "pratt": 2,
            "cowdery": 1
          },
          "mean_max_false_prob": 0.7511
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "forced_assignments": {
            "joseph_smith_holograph": 123,
            "pratt": 54,
            "cowdery": 2
          },
          "mean_max_false_prob": 0.9234
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "forced_assignments": {
            "pratt": 98,
            "spalding": 14,
            "cowdery": 4
          },
          "mean_max_false_prob": 0.88
        },
        "impostor_melville": {
          "n_chunks": 108,
          "forced_assignments": {
            "pratt": 91,
            "spalding": 9,
            "cowdery": 6,
            "joseph_smith_holograph": 2
          },
          "mean_max_false_prob": 0.8643
        }
      },
      "open_set_ensc_negative_control_rejection": {
        "fed_madison": {
          "n_chunks": 15,
          "rejected_as_unknown_rate": 0.4,
          "assignments": {
            "ethan_smith": 7,
            "UNKNOWN": 6,
            "rigdon_early": 2
          }
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "rejected_as_unknown_rate": 0.8994,
          "assignments": {
            "UNKNOWN": 161,
            "joseph_smith_holograph": 11,
            "pratt": 7
          }
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "rejected_as_unknown_rate": 0.1466,
          "assignments": {
            "pratt": 64,
            "spalding": 28,
            "UNKNOWN": 17,
            "cowdery": 6,
            "joseph_smith_holograph": 1
          }
        },
        "impostor_melville": {
          "n_chunks": 108,
          "rejected_as_unknown_rate": 0.1759,
          "assignments": {
            "pratt": 58,
            "UNKNOWN": 19,
            "cowdery": 15,
            "spalding": 13,
            "ethan_smith": 3
          }
        }
      },
      "overall_open_set_rejection_rate": 0.4856
    },
    "controlled": {
      "federalist_heldout_n_chunks": 19,
      "federalist_closed_nsc_accuracy": 1.0,
      "federalist_open_ensc_accuracy_all": 0.8947,
      "federalist_open_ensc_false_reject_rate": 0.1053,
      "closed_set_nsc_negative_control_failure": {
        "fed_madison": {
          "n_chunks": 15,
          "forced_assignments": {
            "ethan_smith": 12,
            "pratt": 2,
            "cowdery": 1
          },
          "mean_max_false_prob": 0.7511
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "forced_assignments": {
            "joseph_smith_holograph": 123,
            "pratt": 54,
            "cowdery": 2
          },
          "mean_max_false_prob": 0.9234
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "forced_assignments": {
            "pratt": 98,
            "spalding": 14,
            "cowdery": 4
          },
          "mean_max_false_prob": 0.88
        },
        "impostor_melville": {
          "n_chunks": 108,
          "forced_assignments": {
            "pratt": 91,
            "spalding": 9,
            "cowdery": 6,
            "joseph_smith_holograph": 2
          },
          "mean_max_false_prob": 0.8643
        }
      },
      "open_set_ensc_negative_control_rejection": {
        "fed_madison": {
          "n_chunks": 15,
          "rejected_as_unknown_rate": 0.4,
          "assignments": {
            "ethan_smith": 7,
            "UNKNOWN": 6,
            "rigdon_early": 2
          }
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "rejected_as_unknown_rate": 0.8994,
          "assignments": {
            "UNKNOWN": 161,
            "joseph_smith_holograph": 11,
            "pratt": 7
          }
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "rejected_as_unknown_rate": 0.1466,
          "assignments": {
            "pratt": 64,
            "spalding": 28,
            "UNKNOWN": 17,
            "cowdery": 6,
            "joseph_smith_holograph": 1
          }
        },
        "impostor_melville": {
          "n_chunks": 108,
          "rejected_as_unknown_rate": 0.1759,
          "assignments": {
            "pratt": 58,
            "UNKNOWN": 19,
            "cowdery": 15,
            "spalding": 13,
            "ethan_smith": 3
          }
        }
      },
      "overall_open_set_rejection_rate": 0.4856
    }
  },
  "exp04_open_set_attribution": {
    "raw": {
      "cosine_delta_fed_accuracy_all": 0.7222,
      "cosine_delta_fed_false_reject_rate": 0.0,
      "cosine_delta_oos_rejection_rate": 0.0,
      "cosine_delta_global_cutoff": 1.1311,
      "cosine_delta_pos_median_dist": 0.9165,
      "cosine_delta_oos_median_dist": 1.0,
      "gi_same_author_mean_score": 0.9639,
      "gi_diff_author_mean_score": 0.9347,
      "gi_oos_mean_score": 0.0118,
      "gi_accuracy_at_0_5": 0.5
    },
    "controlled": {
      "cosine_delta_fed_accuracy_all": 0.7222,
      "cosine_delta_fed_false_reject_rate": 0.0,
      "cosine_delta_oos_rejection_rate": 0.0,
      "cosine_delta_global_cutoff": 1.1311,
      "cosine_delta_pos_median_dist": 0.9165,
      "cosine_delta_oos_median_dist": 1.0,
      "gi_same_author_mean_score": 0.9639,
      "gi_diff_author_mean_score": 0.9347,
      "gi_oos_mean_score": 0.0118,
      "gi_accuracy_at_0_5": 0.5
    }
  }
}
```

## 3. Primary Results
```json
{
  "chunk_size_sensitivity": {
    "size_1000": {
      "joseph_smith_dictated": 0.842,
      "kjv_1769": 0.9373,
      "cowdery": 1.0015,
      "ethan_smith": 1.022,
      "joseph_smith_holograph": 1.0296,
      "rigdon_early": 1.042,
      "phelps": 1.0477,
      "spalding": 1.0658,
      "pseudo_biblical": 1.0672,
      "pratt": 1.1142
    },
    "size_2000": {
      "joseph_smith_dictated": 0.8116,
      "kjv_1769": 0.9268,
      "cowdery": 0.9904,
      "ethan_smith": 1.0269,
      "joseph_smith_holograph": 1.0319,
      "rigdon_early": 1.0493,
      "phelps": 1.0622,
      "pseudo_biblical": 1.0747,
      "spalding": 1.0792,
      "pratt": 1.1312
    },
    "size_5000": {
      "joseph_smith_dictated": 0.7817,
      "kjv_1769": 0.915,
      "cowdery": 0.9827,
      "joseph_smith_holograph": 1.0226,
      "ethan_smith": 1.0338,
      "rigdon_early": 1.0639,
      "pseudo_biblical": 1.0769,
      "phelps": 1.0793,
      "spalding": 1.0963,
      "pratt": 1.1503
    }
  },
  "chunk_1k_vs_5k_spearman": {
    "rho": 0.9515,
    "p": 2e-05
  },
  "feature_family_concordance": {
    "mfw_50": {
      "joseph_smith_dictated": 0.8262,
      "kjv_1769": 0.8443,
      "phelps": 1.0177,
      "ethan_smith": 1.0213,
      "cowdery": 1.0274,
      "spalding": 1.0539,
      "rigdon_early": 1.0639,
      "joseph_smith_holograph": 1.1206,
      "pseudo_biblical": 1.1242,
      "pratt": 1.2163
    },
    "mfw_100": {
      "joseph_smith_dictated": 0.8192,
      "kjv_1769": 0.9103,
      "phelps": 0.9907,
      "ethan_smith": 0.9996,
      "rigdon_early": 1.0364,
      "joseph_smith_holograph": 1.046,
      "cowdery": 1.0467,
      "pseudo_biblical": 1.0758,
      "spalding": 1.0769,
      "pratt": 1.154
    },
    "mfw_200": {
      "joseph_smith_dictated": 0.8116,
      "kjv_1769": 0.9268,
      "cowdery": 0.9904,
      "ethan_smith": 1.0269,
      "joseph_smith_holograph": 1.0319,
      "rigdon_early": 1.0493,
      "phelps": 1.0622,
      "pseudo_biblical": 1.0747,
      "spalding": 1.0792,
      "pratt": 1.1312
    },
    "mfw_300": {
      "joseph_smith_dictated": 0.8204,
      "kjv_1769": 0.9334,
      "cowdery": 1.0117,
      "phelps": 1.0258,
      "joseph_smith_holograph": 1.0272,
      "rigdon_early": 1.0419,
      "ethan_smith": 1.0482,
      "pseudo_biblical": 1.0593,
      "spalding": 1.0759,
      "pratt": 1.1239
    },
    "char_3": {
      "spalding": 0.895,
      "ethan_smith": 0.9449,
      "pratt": 0.9644,
      "pseudo_biblical": 0.9651,
      "phelps": 0.9988,
      "kjv_1769": 1.0555,
      "joseph_smith_dictated": 1.056,
      "joseph_smith_holograph": 1.0593,
      "cowdery": 1.0849,
      "rigdon_early": 1.0938
    },
    "char_4": {
      "joseph_smith_dictated": 0.8095,
      "kjv_1769": 0.9272,
      "phelps": 0.973,
      "cowdery": 1.0026,
      "ethan_smith": 1.0257,
      "rigdon_early": 1.0312,
      "joseph_smith_holograph": 1.0434,
      "pseudo_biblical": 1.0526,
      "spalding": 1.0862,
      "pratt": 1.1427
    },
    "char_5": {
      "spalding": 0.5879,
      "pratt": 0.6435,
      "pseudo_biblical": 0.6697,
      "joseph_smith_holograph": 0.7567,
      "ethan_smith": 0.8735,
      "phelps": 0.8812,
      "rigdon_early": 0.9726,
      "cowdery": 1.033,
      "joseph_smith_dictated": 1.1283,
      "kjv_1769": 1.3467
    }
  },
  "mfw200_vs_char4_spearman": {
    "rho": 0.8667,
    "p": 0.00117
  },
  "top_feature_ablation": {
    "full_mfw200": {
      "joseph_smith_dictated": 0.8116,
      "kjv_1769": 0.9268,
      "cowdery": 0.9904,
      "ethan_smith": 1.0269,
      "joseph_smith_holograph": 1.0319,
      "rigdon_early": 1.0493,
      "phelps": 1.0622,
      "pseudo_biblical": 1.0747,
      "spalding": 1.0792,
      "pratt": 1.1312
    },
    "drop_top5_mfw": {
      "joseph_smith_dictated": 0.8089,
      "kjv_1769": 0.9298,
      "cowdery": 0.9871,
      "ethan_smith": 1.0239,
      "joseph_smith_holograph": 1.0309,
      "rigdon_early": 1.0441,
      "phelps": 1.065,
      "pseudo_biblical": 1.0754,
      "spalding": 1.0811,
      "pratt": 1.1273
    },
    "drop_top15_mfw": {
      "joseph_smith_dictated": 0.8188,
      "kjv_1769": 0.9442,
      "cowdery": 0.9864,
      "ethan_smith": 1.019,
      "joseph_smith_holograph": 1.0232,
      "rigdon_early": 1.0339,
      "spalding": 1.0667,
      "pseudo_biblical": 1.0735,
      "phelps": 1.0746,
      "pratt": 1.1031
    }
  },
  "skousen_vs_1830_sensitivity": {
    "skousen_earliest": {
      "joseph_smith_dictated": 0.8116,
      "kjv_1769": 0.9268,
      "cowdery": 0.9904,
      "ethan_smith": 1.0269,
      "joseph_smith_holograph": 1.0319,
      "rigdon_early": 1.0493,
      "phelps": 1.0622,
      "pseudo_biblical": 1.0747,
      "spalding": 1.0792,
      "pratt": 1.1312
    },
    "ed_1830": {
      "joseph_smith_dictated": 0.8156,
      "kjv_1769": 0.9278,
      "cowdery": 0.9902,
      "ethan_smith": 1.0262,
      "joseph_smith_holograph": 1.0351,
      "rigdon_early": 1.0499,
      "phelps": 1.0644,
      "pseudo_biblical": 1.0717,
      "spalding": 1.0789,
      "pratt": 1.1303
    },
    "max_abs_delta": 0.004,
    "spearman_rho": 1.0
  },
  "dictation_shift_calibration": {
    "js_holo_to_js_dictated": 0.6872,
    "fed_hamilton_to_madison": 0.0969,
    "bom_to_js_holograph": 1.1311,
    "bom_to_js_dictated": 0.8349,
    "bom_to_pseudo_biblical": 1.3911,
    "bom_to_kjv_1769": 1.2506
  },
  "ocr_noise_correlation": {
    "n_candidate_docs": 80,
    "spearman_rho": 0.3458,
    "spearman_p": 0.00168
  },
  "lodo_jackknife_closest_class_counts": {
    "joseph_smith_dictated": 34,
    "kjv_1769": 1
  }
}
```

## 4. Falsification & Confounders
- Dictation-vs.-writing shift calibration reveals how far oral dictation + scribal mediation (JS holograph -> JS dictated) can move a single author in stylometric space relative to two distinct authors (Hamilton -> Madison).
- Any candidate ranking that flips between MFW-200 and Char-4-grams or between 1k and 5k chunks should be treated as unstable / hypothesis-generating rather than robust.
- Comparing Skousen Earliest Text vs. 1830 First Edition quantifies whether John Gilbert / Oliver Cowdery's 1830 typesetting/copying changes stylometric distances.
