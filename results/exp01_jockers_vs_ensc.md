# Experiment 1: Jockers (2008) Closed-Set NSC vs. Schaalje (2011) Open-Set ENSC

## 1. Exact Dataset & Preprocessing State
```json
{
  "primary_bom": "Royal Skousen, The Earliest Text (2009) \u2014 WinRT OCR audited",
  "jockers_source": "Stanford Digital Repository PURL rs276tc2764 (dataMatrix.txt)",
  "chunk_size_words": 2000,
  "pipelines": [
    "raw (Pipeline A)",
    "controlled KJV+formula masked (Pipeline B)"
  ],
  "punctuation_features": "NONE (strictly stripped)",
  "js_holograph_isolation": "Verified 1829-1839 JSP holographs only; clerk-dictated D&C isolated separately",
  "rigdon_split": "rigdon_early (1838) strictly separated from post-1863 writings"
}
```

## 2. Control-Group Sanity Check
```json
{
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
}
```

## 3. Primary Results
```json
{
  "jockers_2008_stanford_nsc_replication": {
    "n_candidates_docs": 217,
    "n_bom_chapters": 239,
    "n_features": 106,
    "cv_threshold": 0.25,
    "candidate_classes": {
      "barlow": 12,
      "cowdery": 19,
      "isaiah_malachi": 70,
      "longfellow": 23,
      "pratt": 53,
      "rigdon": 23,
      "spalding": 17
    },
    "bom_assigned_counts": {
      "isaiah_malachi": 78,
      "rigdon": 72,
      "spalding": 62,
      "cowdery": 17,
      "pratt": 8,
      "longfellow": 2
    },
    "bom_assigned_shares": {
      "isaiah_malachi": 0.3264,
      "rigdon": 0.3013,
      "spalding": 0.2594,
      "cowdery": 0.0711,
      "pratt": 0.0335,
      "longfellow": 0.0084
    },
    "published_jockers_2008_benchmark_shares": {
      "rigdon": 0.39,
      "isaiah_malachi": 0.26,
      "spalding": 0.22,
      "cowdery": 0.08,
      "pratt": 0.04,
      "longfellow": 0.01,
      "barlow": 0.0
    },
    "mean_max_closed_set_prob": 0.8258
  },
  "skousen_earliest_text_regimes": {
    "raw": {
      "A_no_js_19c_candidates": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "phelps",
          "pratt",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 211,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "cowdery": 0.4478,
          "pratt": 0.2612,
          "phelps": 0.1269,
          "ethan_smith": 0.0896,
          "rigdon_early": 0.0746
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.9925,
          "phelps": 0.0075
        },
        "open_ensc_unknown_rate": 0.9925,
        "median_min_distance": 494.58
      },
      "B_with_js_holograph": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "joseph_smith_holograph",
          "phelps",
          "pratt",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 214,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "cowdery": 0.4478,
          "pratt": 0.2239,
          "phelps": 0.1194,
          "joseph_smith_holograph": 0.0896,
          "ethan_smith": 0.0821,
          "rigdon_early": 0.0373
        },
        "open_ensc_shares": {
          "UNKNOWN": 1.0
        },
        "open_ensc_unknown_rate": 1.0,
        "median_min_distance": 503.61
      },
      "C_with_js_holo_and_dictated": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "joseph_smith_dictated",
          "joseph_smith_holograph",
          "phelps",
          "pratt",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 265,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "joseph_smith_dictated": 0.6791,
          "cowdery": 0.1194,
          "ethan_smith": 0.097,
          "pratt": 0.0821,
          "rigdon_early": 0.0224
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.6418,
          "joseph_smith_dictated": 0.3582
        },
        "open_ensc_unknown_rate": 0.6418,
        "median_min_distance": 338.13
      },
      "D_with_pseudo_biblical_controls": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "joseph_smith_holograph",
          "phelps",
          "pratt",
          "pseudo_biblical",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 503,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "pseudo_biblical": 0.9627,
          "joseph_smith_holograph": 0.0224,
          "cowdery": 0.0149
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.9179,
          "pseudo_biblical": 0.0821
        },
        "open_ensc_unknown_rate": 0.9179,
        "median_min_distance": 466.58
      }
    },
    "controlled": {
      "A_no_js_19c_candidates": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "phelps",
          "pratt",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 211,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "cowdery": 0.375,
          "pratt": 0.3167,
          "ethan_smith": 0.1667,
          "phelps": 0.1,
          "rigdon_early": 0.0417
        },
        "open_ensc_shares": {
          "UNKNOWN": 1.0
        },
        "open_ensc_unknown_rate": 1.0,
        "median_min_distance": 492.27
      },
      "B_with_js_holograph": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "joseph_smith_holograph",
          "phelps",
          "pratt",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 214,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "cowdery": 0.3583,
          "pratt": 0.275,
          "ethan_smith": 0.1583,
          "joseph_smith_holograph": 0.1083,
          "phelps": 0.075,
          "rigdon_early": 0.025
        },
        "open_ensc_shares": {
          "UNKNOWN": 1.0
        },
        "open_ensc_unknown_rate": 1.0,
        "median_min_distance": 502.91
      },
      "C_with_js_holo_and_dictated": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "joseph_smith_dictated",
          "joseph_smith_holograph",
          "phelps",
          "pratt",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 265,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "joseph_smith_dictated": 0.6333,
          "ethan_smith": 0.1583,
          "pratt": 0.1,
          "cowdery": 0.1,
          "rigdon_early": 0.0083
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.6333,
          "joseph_smith_dictated": 0.3667
        },
        "open_ensc_unknown_rate": 0.6333,
        "median_min_distance": 329.65
      },
      "D_with_pseudo_biblical_controls": {
        "candidate_classes_present": [
          "cowdery",
          "ethan_smith",
          "joseph_smith_holograph",
          "phelps",
          "pratt",
          "pseudo_biblical",
          "rigdon_early",
          "spalding"
        ],
        "n_candidate_chunks": 502,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "pseudo_biblical": 0.9583,
          "joseph_smith_holograph": 0.0167,
          "cowdery": 0.0167,
          "rigdon_early": 0.0083
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.9,
          "pseudo_biblical": 0.1
        },
        "open_ensc_unknown_rate": 0.9,
        "median_min_distance": 452.68
      }
    }
  }
}
```

## 4. Falsification & Confounders
- Closed-set NSC forces probabilities to sum to 1.0 even for unrelated authors (Dickens, Hawthorne, Melville, Madison), proving closed-set outputs cannot establish authorship.
- Open-set rejection to UNKNOWN could reflect genre/register mismatch (biblical pastiche vs. letters/treatises) rather than strictly different authorship — tested directly in Regime D and Experiment 4.
- Candidate sample sizes vary widely (e.g., Pratt >200k words vs. JS holographs/Cowdery/Rigdon smaller corpora); ENSC adjusts for chunk length but small candidate classes still carry wider variance.
