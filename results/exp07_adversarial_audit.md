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
            "ethan_smith": 13,
            "rigdon_early": 2
          },
          "mean_max_false_prob": 0.8049
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "forced_assignments": {
            "joseph_smith_holograph": 127,
            "pratt": 51,
            "cowdery": 1
          },
          "mean_max_false_prob": 0.9235
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "forced_assignments": {
            "pratt": 99,
            "spalding": 14,
            "cowdery": 3
          },
          "mean_max_false_prob": 0.8745
        },
        "impostor_melville": {
          "n_chunks": 108,
          "forced_assignments": {
            "pratt": 91,
            "spalding": 9,
            "cowdery": 3,
            "rigdon_early": 3,
            "joseph_smith_holograph": 2
          },
          "mean_max_false_prob": 0.8514
        }
      },
      "open_set_ensc_negative_control_rejection": {
        "fed_madison": {
          "n_chunks": 15,
          "rejected_as_unknown_rate": 0.1333,
          "assignments": {
            "ethan_smith": 11,
            "rigdon_early": 2,
            "UNKNOWN": 2
          }
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "rejected_as_unknown_rate": 0.7542,
          "assignments": {
            "UNKNOWN": 135,
            "joseph_smith_holograph": 30,
            "pratt": 14
          }
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "rejected_as_unknown_rate": 0.1121,
          "assignments": {
            "pratt": 63,
            "spalding": 32,
            "UNKNOWN": 13,
            "cowdery": 6,
            "joseph_smith_holograph": 1,
            "rigdon_early": 1
          }
        },
        "impostor_melville": {
          "n_chunks": 108,
          "rejected_as_unknown_rate": 0.1667,
          "assignments": {
            "pratt": 57,
            "UNKNOWN": 18,
            "cowdery": 12,
            "spalding": 11,
            "rigdon_early": 5,
            "ethan_smith": 4,
            "joseph_smith_holograph": 1
          }
        }
      },
      "overall_open_set_rejection_rate": 0.4019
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
            "ethan_smith": 13,
            "rigdon_early": 2
          },
          "mean_max_false_prob": 0.8049
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "forced_assignments": {
            "joseph_smith_holograph": 127,
            "pratt": 51,
            "cowdery": 1
          },
          "mean_max_false_prob": 0.9235
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "forced_assignments": {
            "pratt": 99,
            "spalding": 14,
            "cowdery": 3
          },
          "mean_max_false_prob": 0.8745
        },
        "impostor_melville": {
          "n_chunks": 108,
          "forced_assignments": {
            "pratt": 91,
            "spalding": 9,
            "cowdery": 3,
            "rigdon_early": 3,
            "joseph_smith_holograph": 2
          },
          "mean_max_false_prob": 0.8514
        }
      },
      "open_set_ensc_negative_control_rejection": {
        "fed_madison": {
          "n_chunks": 15,
          "rejected_as_unknown_rate": 0.1333,
          "assignments": {
            "ethan_smith": 11,
            "rigdon_early": 2,
            "UNKNOWN": 2
          }
        },
        "impostor_dickens": {
          "n_chunks": 179,
          "rejected_as_unknown_rate": 0.7542,
          "assignments": {
            "UNKNOWN": 135,
            "joseph_smith_holograph": 30,
            "pratt": 14
          }
        },
        "impostor_hawthorne": {
          "n_chunks": 116,
          "rejected_as_unknown_rate": 0.1121,
          "assignments": {
            "pratt": 63,
            "spalding": 32,
            "UNKNOWN": 13,
            "cowdery": 6,
            "joseph_smith_holograph": 1,
            "rigdon_early": 1
          }
        },
        "impostor_melville": {
          "n_chunks": 108,
          "rejected_as_unknown_rate": 0.1667,
          "assignments": {
            "pratt": 57,
            "UNKNOWN": 18,
            "cowdery": 12,
            "spalding": 11,
            "rigdon_early": 5,
            "ethan_smith": 4,
            "joseph_smith_holograph": 1
          }
        }
      },
      "overall_open_set_rejection_rate": 0.4019
    }
  },
  "exp04_open_set_attribution": {
    "raw": {
      "cosine_delta_fed_accuracy_all": 0.8889,
      "cosine_delta_fed_false_reject_rate": 0.0556,
      "cosine_delta_oos_rejection_rate": 1.0,
      "cosine_delta_global_cutoff": 0.4798,
      "cosine_delta_pos_median_dist": 0.3258,
      "cosine_delta_oos_median_dist": 1.146,
      "gi_same_author_mean_score": 0.9639,
      "gi_diff_author_mean_score": 0.9347,
      "gi_oos_mean_score": 0.0118,
      "gi_pairwise_accuracy": 0.6111,
      "gi_oos_rejection_rate_at_0_5": 1.0,
      "gi_accuracy_at_0_5": 0.5
    },
    "controlled": {
      "cosine_delta_fed_accuracy_all": 0.8889,
      "cosine_delta_fed_false_reject_rate": 0.0556,
      "cosine_delta_oos_rejection_rate": 1.0,
      "cosine_delta_global_cutoff": 0.4798,
      "cosine_delta_pos_median_dist": 0.3258,
      "cosine_delta_oos_median_dist": 1.146,
      "gi_same_author_mean_score": 0.9639,
      "gi_diff_author_mean_score": 0.9347,
      "gi_oos_mean_score": 0.0118,
      "gi_pairwise_accuracy": 0.6111,
      "gi_oos_rejection_rate_at_0_5": 1.0,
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
      "joseph_smith_dictated": 0.8426,
      "kjv_1769": 0.936,
      "rigdon_early": 0.985,
      "cowdery": 1.0051,
      "ethan_smith": 1.0245,
      "joseph_smith_holograph": 1.0302,
      "pseudo_biblical": 1.066,
      "spalding": 1.0681,
      "phelps": 1.0855,
      "pratt": 1.1182
    },
    "size_2000": {
      "joseph_smith_dictated": 0.8115,
      "kjv_1769": 0.9245,
      "rigdon_early": 0.9888,
      "cowdery": 0.9928,
      "ethan_smith": 1.0288,
      "joseph_smith_holograph": 1.0339,
      "pseudo_biblical": 1.0757,
      "spalding": 1.0809,
      "phelps": 1.085,
      "pratt": 1.1342
    },
    "size_5000": {
      "joseph_smith_dictated": 0.7813,
      "kjv_1769": 0.9122,
      "rigdon_early": 0.985,
      "cowdery": 0.9856,
      "joseph_smith_holograph": 1.0254,
      "ethan_smith": 1.0359,
      "pseudo_biblical": 1.0789,
      "phelps": 1.0874,
      "spalding": 1.0985,
      "pratt": 1.154
    }
  },
  "chunk_1k_vs_5k_spearman": {
    "rho": 0.9758,
    "p": 0.0
  },
  "feature_family_concordance": {
    "mfw_50": {
      "joseph_smith_dictated": 0.8248,
      "kjv_1769": 0.8408,
      "rigdon_early": 1.0044,
      "ethan_smith": 1.0216,
      "cowdery": 1.0283,
      "spalding": 1.0533,
      "joseph_smith_holograph": 1.1212,
      "pseudo_biblical": 1.1217,
      "pratt": 1.2167,
      "phelps": 1.2408
    },
    "mfw_100": {
      "joseph_smith_dictated": 0.8184,
      "kjv_1769": 0.9068,
      "ethan_smith": 1.0,
      "rigdon_early": 1.0312,
      "joseph_smith_holograph": 1.047,
      "cowdery": 1.0485,
      "pseudo_biblical": 1.0739,
      "spalding": 1.0774,
      "phelps": 1.138,
      "pratt": 1.155
    },
    "mfw_200": {
      "joseph_smith_dictated": 0.8115,
      "kjv_1769": 0.9245,
      "rigdon_early": 0.9888,
      "cowdery": 0.9928,
      "ethan_smith": 1.0288,
      "joseph_smith_holograph": 1.0339,
      "pseudo_biblical": 1.0757,
      "spalding": 1.0809,
      "phelps": 1.085,
      "pratt": 1.1342
    },
    "mfw_300": {
      "joseph_smith_dictated": 0.8202,
      "kjv_1769": 0.9324,
      "rigdon_early": 1.0028,
      "cowdery": 1.0124,
      "joseph_smith_holograph": 1.03,
      "phelps": 1.0426,
      "ethan_smith": 1.0478,
      "pseudo_biblical": 1.0603,
      "spalding": 1.0775,
      "pratt": 1.1262
    },
    "char_3": {
      "joseph_smith_dictated": 0.8342,
      "kjv_1769": 0.9118,
      "rigdon_early": 1.0044,
      "cowdery": 1.0185,
      "pseudo_biblical": 1.0502,
      "ethan_smith": 1.0579,
      "joseph_smith_holograph": 1.0584,
      "phelps": 1.0944,
      "spalding": 1.0991,
      "pratt": 1.1269
    },
    "char_4": {
      "joseph_smith_dictated": 0.8093,
      "kjv_1769": 0.9245,
      "rigdon_early": 0.99,
      "cowdery": 1.0049,
      "ethan_smith": 1.0277,
      "joseph_smith_holograph": 1.0447,
      "pseudo_biblical": 1.0532,
      "spalding": 1.0882,
      "phelps": 1.0903,
      "pratt": 1.1453
    },
    "char_5": {
      "joseph_smith_dictated": 0.7409,
      "kjv_1769": 0.8852,
      "rigdon_early": 0.9855,
      "cowdery": 1.028,
      "ethan_smith": 1.0551,
      "joseph_smith_holograph": 1.0608,
      "pseudo_biblical": 1.1057,
      "phelps": 1.114,
      "spalding": 1.1206,
      "pratt": 1.2068
    }
  },
  "mfw200_vs_char4_spearman": {
    "rho": 1.0,
    "p": 0.0
  },
  "top_feature_ablation": {
    "full_mfw200": {
      "joseph_smith_dictated": 0.8115,
      "kjv_1769": 0.9245,
      "rigdon_early": 0.9888,
      "cowdery": 0.9928,
      "ethan_smith": 1.0288,
      "joseph_smith_holograph": 1.0339,
      "pseudo_biblical": 1.0757,
      "spalding": 1.0809,
      "phelps": 1.085,
      "pratt": 1.1342
    },
    "drop_top5_mfw": {
      "joseph_smith_dictated": 0.8088,
      "kjv_1769": 0.9275,
      "rigdon_early": 0.9834,
      "cowdery": 0.9893,
      "ethan_smith": 1.0257,
      "joseph_smith_holograph": 1.0329,
      "pseudo_biblical": 1.0764,
      "spalding": 1.0826,
      "phelps": 1.0866,
      "pratt": 1.1303
    },
    "drop_top15_mfw": {
      "joseph_smith_dictated": 0.8175,
      "kjv_1769": 0.9389,
      "cowdery": 0.9864,
      "rigdon_early": 0.9933,
      "ethan_smith": 1.0227,
      "joseph_smith_holograph": 1.0246,
      "spalding": 1.0671,
      "pseudo_biblical": 1.0755,
      "phelps": 1.082,
      "pratt": 1.1086
    }
  },
  "skousen_vs_1830_sensitivity": {
    "skousen_earliest": {
      "joseph_smith_dictated": 0.8115,
      "kjv_1769": 0.9245,
      "rigdon_early": 0.9888,
      "cowdery": 0.9928,
      "ethan_smith": 1.0288,
      "joseph_smith_holograph": 1.0339,
      "pseudo_biblical": 1.0757,
      "spalding": 1.0809,
      "phelps": 1.085,
      "pratt": 1.1342
    },
    "ed_1830": {
      "joseph_smith_dictated": 0.8154,
      "kjv_1769": 0.9254,
      "rigdon_early": 0.9898,
      "cowdery": 0.9926,
      "ethan_smith": 1.0281,
      "joseph_smith_holograph": 1.0371,
      "pseudo_biblical": 1.0727,
      "spalding": 1.0805,
      "phelps": 1.0882,
      "pratt": 1.1333
    },
    "max_abs_delta": 0.0039,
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
    "spearman_rho": 0.3579,
    "spearman_p": 0.00112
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
