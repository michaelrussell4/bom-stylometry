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
}
```

## 3. Primary Results
```json
{
  "jockers_2008_stanford_nsc_replication": {
    "n_candidates_docs": 198,
    "n_bom_chapters": 258,
    "n_features": 106,
    "cv_threshold": 0.5,
    "candidate_classes": {
      "barlow": 12,
      "isaiah_malachi": 70,
      "longfellow": 23,
      "pratt": 53,
      "rigdon": 23,
      "spalding": 17
    },
    "bom_assigned_counts": {
      "rigdon": 92,
      "isaiah_malachi": 80,
      "spalding": 71,
      "pratt": 14,
      "longfellow": 1
    },
    "bom_assigned_shares": {
      "rigdon": 0.3566,
      "isaiah_malachi": 0.3101,
      "spalding": 0.2752,
      "pratt": 0.0543,
      "longfellow": 0.0039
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
    "mean_max_closed_set_prob": 0.8268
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
        "n_candidate_chunks": 199,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "phelps": 0.5597,
          "cowdery": 0.2313,
          "pratt": 0.1343,
          "ethan_smith": 0.0522,
          "rigdon_early": 0.0224
        },
        "open_ensc_shares": {
          "UNKNOWN": 1.0
        },
        "open_ensc_unknown_rate": 1.0,
        "median_min_distance": 576.17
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
        "n_candidate_chunks": 202,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "phelps": 0.5149,
          "cowdery": 0.2239,
          "pratt": 0.1269,
          "ethan_smith": 0.0672,
          "joseph_smith_holograph": 0.0448,
          "rigdon_early": 0.0224
        },
        "open_ensc_shares": {
          "UNKNOWN": 1.0
        },
        "open_ensc_unknown_rate": 1.0,
        "median_min_distance": 563.38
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
        "n_candidate_chunks": 253,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "joseph_smith_dictated": 0.6418,
          "cowdery": 0.1194,
          "ethan_smith": 0.097,
          "pratt": 0.0746,
          "phelps": 0.0448,
          "rigdon_early": 0.0224
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.6866,
          "joseph_smith_dictated": 0.3134
        },
        "open_ensc_unknown_rate": 0.6866,
        "median_min_distance": 364.76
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
        "n_candidate_chunks": 491,
        "n_bom_chunks": 134,
        "closed_nsc_forced_shares": {
          "pseudo_biblical": 0.9254,
          "joseph_smith_holograph": 0.0224,
          "rigdon_early": 0.0224,
          "cowdery": 0.0149,
          "phelps": 0.0149
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.9478,
          "pseudo_biblical": 0.0522
        },
        "open_ensc_unknown_rate": 0.9478,
        "median_min_distance": 491.67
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
        "n_candidate_chunks": 199,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "phelps": 0.4167,
          "pratt": 0.25,
          "cowdery": 0.2083,
          "ethan_smith": 0.1083,
          "rigdon_early": 0.0167
        },
        "open_ensc_shares": {
          "UNKNOWN": 1.0
        },
        "open_ensc_unknown_rate": 1.0,
        "median_min_distance": 542.46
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
        "n_candidate_chunks": 202,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "phelps": 0.375,
          "pratt": 0.2167,
          "cowdery": 0.2,
          "ethan_smith": 0.15,
          "joseph_smith_holograph": 0.0417,
          "rigdon_early": 0.0167
        },
        "open_ensc_shares": {
          "UNKNOWN": 1.0
        },
        "open_ensc_unknown_rate": 1.0,
        "median_min_distance": 547.61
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
        "n_candidate_chunks": 253,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "joseph_smith_dictated": 0.6333,
          "ethan_smith": 0.15,
          "pratt": 0.1083,
          "cowdery": 0.1,
          "rigdon_early": 0.0083
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.675,
          "joseph_smith_dictated": 0.325
        },
        "open_ensc_unknown_rate": 0.675,
        "median_min_distance": 356.04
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
        "n_candidate_chunks": 490,
        "n_bom_chunks": 120,
        "closed_nsc_forced_shares": {
          "pseudo_biblical": 0.9333,
          "phelps": 0.0167,
          "joseph_smith_holograph": 0.0167,
          "cowdery": 0.0167,
          "rigdon_early": 0.0167
        },
        "open_ensc_shares": {
          "UNKNOWN": 0.925,
          "pseudo_biblical": 0.075
        },
        "open_ensc_unknown_rate": 0.925,
        "median_min_distance": 466.58
      }
    }
  }
}
```

## 4. Falsification & Confounders
- Closed-set NSC forces probabilities to sum to 1.0 even for unrelated authors (Dickens, Hawthorne, Melville, Madison), proving closed-set outputs cannot establish authorship.
- Open-set rejection to UNKNOWN could reflect genre/register mismatch (biblical pastiche vs. letters/treatises) rather than strictly different authorship — tested directly in Regime D and Experiment 4.
- Candidate sample sizes vary widely (e.g., Pratt >200k words vs. JS holographs/Cowdery/Rigdon smaller corpora); ENSC adjusts for chunk length but small candidate classes still carry wider variance.
