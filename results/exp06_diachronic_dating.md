# Experiment 6: Diachronic Language-Model Perplexity & EME Syntactic Dating (1500-1850)

## 1. Exact Dataset & Preprocessing State
```json
{
  "primary_bom": "Skousen Earliest Text (Pipeline A & B)",
  "diachronic_corpus": "EEBO-TCP / ECCO-TCP / Evans-TCP stratified 20-year bins",
  "lm_model": "Interpolated Witten-Bell word 3-gram LM (strictly zero-punctuation)",
  "matched_budget_words_per_bin": 160000,
  "bootstrap_seeds": 3
}
```

## 2. Control-Group Sanity Check
```json
{
  "best_tcp_bin_by_text": {
    "bom_earliest_raw": {
      "best_bin": "1700_1719",
      "min_ppl": 315.63,
      "top_3": [
        [
          "1700_1719",
          315.63
        ],
        [
          "1720_1739",
          337.17
        ],
        [
          "1660_1679",
          352.78
        ]
      ]
    },
    "bom_earliest_ctrl": {
      "best_bin": "1700_1719",
      "min_ppl": 343.08,
      "top_3": [
        [
          "1700_1719",
          343.08
        ],
        [
          "1720_1739",
          369.62
        ],
        [
          "1660_1679",
          381.96
        ]
      ]
    },
    "kjv_1769_control": {
      "best_bin": "1700_1719",
      "min_ppl": 469.86,
      "top_3": [
        [
          "1700_1719",
          469.86
        ],
        [
          "1720_1739",
          498.67
        ],
        [
          "1660_1679",
          537.08
        ]
      ]
    },
    "prose_19c_control": {
      "best_bin": "1780_1799",
      "min_ppl": 1947.05,
      "top_3": [
        [
          "1780_1799",
          1947.05
        ],
        [
          "1740_1759",
          2467.46
        ],
        [
          "1760_1779",
          2556.47
        ]
      ]
    },
    "js_holograph": {
      "best_bin": "1740_1759",
      "min_ppl": 846.9,
      "top_3": [
        [
          "1740_1759",
          846.9
        ],
        [
          "1720_1739",
          872.42
        ],
        [
          "1760_1779",
          882.0
        ]
      ]
    },
    "spalding_oberlin": {
      "best_bin": "1780_1799",
      "min_ppl": 1512.63,
      "top_3": [
        [
          "1780_1799",
          1512.63
        ],
        [
          "1760_1779",
          1538.58
        ],
        [
          "1740_1759",
          1835.09
        ]
      ]
    },
    "pseudo_biblical_sample": {
      "best_bin": "1700_1719",
      "min_ppl": 759.52,
      "top_3": [
        [
          "1700_1719",
          759.52
        ],
        [
          "1720_1739",
          786.76
        ],
        [
          "1660_1679",
          904.51
        ]
      ]
    }
  },
  "expected_sanity": "KJV 1769 should hit minimum perplexity in 1560-1660 EME; 19th-c prose should hit minimum in 1760-1799 (latest TCP bin)."
}
```

## 3. Primary Results
```json
{
  "perplexity_curve": {
    "1500_1519": {
      "train_budget_words": 160000,
      "n_docs_pool": 19,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 2880.72,
          "sd": 133.69
        },
        "bom_earliest_ctrl": {
          "mean": 3131.8,
          "sd": 157.3
        },
        "kjv_1769_control": {
          "mean": 2780.13,
          "sd": 159.39
        },
        "prose_19c_control": {
          "mean": 9951.88,
          "sd": 289.84
        },
        "js_holograph": {
          "mean": 4892.62,
          "sd": 147.85
        },
        "spalding_oberlin": {
          "mean": 9345.97,
          "sd": 332.77
        },
        "pseudo_biblical_sample": {
          "mean": 3342.57,
          "sd": 39.31
        }
      }
    },
    "1520_1539": {
      "train_budget_words": 160000,
      "n_docs_pool": 29,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 1614.84,
          "sd": 68.14
        },
        "bom_earliest_ctrl": {
          "mean": 1714.48,
          "sd": 36.95
        },
        "kjv_1769_control": {
          "mean": 1806.24,
          "sd": 140.03
        },
        "prose_19c_control": {
          "mean": 7730.73,
          "sd": 85.44
        },
        "js_holograph": {
          "mean": 3176.71,
          "sd": 101.47
        },
        "spalding_oberlin": {
          "mean": 6575.89,
          "sd": 81.32
        },
        "pseudo_biblical_sample": {
          "mean": 2218.95,
          "sd": 131.84
        }
      }
    },
    "1540_1559": {
      "train_budget_words": 160000,
      "n_docs_pool": 27,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 1117.2,
          "sd": 57.4
        },
        "bom_earliest_ctrl": {
          "mean": 1172.81,
          "sd": 61.89
        },
        "kjv_1769_control": {
          "mean": 1333.62,
          "sd": 37.35
        },
        "prose_19c_control": {
          "mean": 6353.78,
          "sd": 77.64
        },
        "js_holograph": {
          "mean": 2562.46,
          "sd": 28.46
        },
        "spalding_oberlin": {
          "mean": 5236.84,
          "sd": 77.36
        },
        "pseudo_biblical_sample": {
          "mean": 1820.03,
          "sd": 27.56
        }
      }
    },
    "1560_1579": {
      "train_budget_words": 160000,
      "n_docs_pool": 26,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 915.3,
          "sd": 27.19
        },
        "bom_earliest_ctrl": {
          "mean": 939.65,
          "sd": 31.8
        },
        "kjv_1769_control": {
          "mean": 1170.47,
          "sd": 44.0
        },
        "prose_19c_control": {
          "mean": 5160.32,
          "sd": 148.5
        },
        "js_holograph": {
          "mean": 2078.57,
          "sd": 69.37
        },
        "spalding_oberlin": {
          "mean": 3948.58,
          "sd": 60.5
        },
        "pseudo_biblical_sample": {
          "mean": 1546.37,
          "sd": 79.35
        }
      }
    },
    "1580_1599": {
      "train_budget_words": 160000,
      "n_docs_pool": 26,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 788.22,
          "sd": 15.16
        },
        "bom_earliest_ctrl": {
          "mean": 832.21,
          "sd": 17.89
        },
        "kjv_1769_control": {
          "mean": 1013.24,
          "sd": 46.6
        },
        "prose_19c_control": {
          "mean": 5022.52,
          "sd": 39.45
        },
        "js_holograph": {
          "mean": 2019.31,
          "sd": 35.4
        },
        "spalding_oberlin": {
          "mean": 3831.66,
          "sd": 50.81
        },
        "pseudo_biblical_sample": {
          "mean": 1378.79,
          "sd": 36.03
        }
      }
    },
    "1600_1619": {
      "train_budget_words": 160000,
      "n_docs_pool": 25,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 738.85,
          "sd": 10.34
        },
        "bom_earliest_ctrl": {
          "mean": 774.02,
          "sd": 11.05
        },
        "kjv_1769_control": {
          "mean": 901.02,
          "sd": 23.28
        },
        "prose_19c_control": {
          "mean": 4543.99,
          "sd": 41.61
        },
        "js_holograph": {
          "mean": 1817.8,
          "sd": 9.99
        },
        "spalding_oberlin": {
          "mean": 3471.96,
          "sd": 30.67
        },
        "pseudo_biblical_sample": {
          "mean": 1246.77,
          "sd": 39.51
        }
      }
    },
    "1620_1639": {
      "train_budget_words": 160000,
      "n_docs_pool": 30,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 560.84,
          "sd": 15.22
        },
        "bom_earliest_ctrl": {
          "mean": 563.42,
          "sd": 11.19
        },
        "kjv_1769_control": {
          "mean": 718.43,
          "sd": 10.7
        },
        "prose_19c_control": {
          "mean": 3969.88,
          "sd": 77.62
        },
        "js_holograph": {
          "mean": 1459.82,
          "sd": 37.94
        },
        "spalding_oberlin": {
          "mean": 2914.6,
          "sd": 20.43
        },
        "pseudo_biblical_sample": {
          "mean": 1072.91,
          "sd": 69.87
        }
      }
    },
    "1640_1659": {
      "train_budget_words": 160000,
      "n_docs_pool": 25,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 470.54,
          "sd": 10.17
        },
        "bom_earliest_ctrl": {
          "mean": 472.95,
          "sd": 11.88
        },
        "kjv_1769_control": {
          "mean": 609.8,
          "sd": 17.24
        },
        "prose_19c_control": {
          "mean": 3812.99,
          "sd": 47.46
        },
        "js_holograph": {
          "mean": 1189.9,
          "sd": 24.18
        },
        "spalding_oberlin": {
          "mean": 2687.8,
          "sd": 58.5
        },
        "pseudo_biblical_sample": {
          "mean": 981.01,
          "sd": 30.56
        }
      }
    },
    "1660_1679": {
      "train_budget_words": 160000,
      "n_docs_pool": 25,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 352.78,
          "sd": 6.31
        },
        "bom_earliest_ctrl": {
          "mean": 381.96,
          "sd": 7.13
        },
        "kjv_1769_control": {
          "mean": 537.08,
          "sd": 4.1
        },
        "prose_19c_control": {
          "mean": 3393.13,
          "sd": 40.57
        },
        "js_holograph": {
          "mean": 1066.59,
          "sd": 18.46
        },
        "spalding_oberlin": {
          "mean": 2433.36,
          "sd": 32.59
        },
        "pseudo_biblical_sample": {
          "mean": 904.51,
          "sd": 20.01
        }
      }
    },
    "1680_1699": {
      "train_budget_words": 160000,
      "n_docs_pool": 26,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 377.46,
          "sd": 29.36
        },
        "bom_earliest_ctrl": {
          "mean": 403.78,
          "sd": 25.26
        },
        "kjv_1769_control": {
          "mean": 556.96,
          "sd": 53.62
        },
        "prose_19c_control": {
          "mean": 2849.2,
          "sd": 104.47
        },
        "js_holograph": {
          "mean": 947.1,
          "sd": 22.96
        },
        "spalding_oberlin": {
          "mean": 2123.47,
          "sd": 42.92
        },
        "pseudo_biblical_sample": {
          "mean": 955.78,
          "sd": 38.96
        }
      }
    },
    "1700_1719": {
      "train_budget_words": 160000,
      "n_docs_pool": 19,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 315.63,
          "sd": 2.01
        },
        "bom_earliest_ctrl": {
          "mean": 343.08,
          "sd": 2.65
        },
        "kjv_1769_control": {
          "mean": 469.86,
          "sd": 5.67
        },
        "prose_19c_control": {
          "mean": 3204.91,
          "sd": 20.57
        },
        "js_holograph": {
          "mean": 985.2,
          "sd": 34.57
        },
        "spalding_oberlin": {
          "mean": 2205.56,
          "sd": 24.37
        },
        "pseudo_biblical_sample": {
          "mean": 759.52,
          "sd": 10.89
        }
      }
    },
    "1720_1739": {
      "train_budget_words": 160000,
      "n_docs_pool": 18,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 337.17,
          "sd": 6.42
        },
        "bom_earliest_ctrl": {
          "mean": 369.62,
          "sd": 2.57
        },
        "kjv_1769_control": {
          "mean": 498.67,
          "sd": 17.37
        },
        "prose_19c_control": {
          "mean": 2986.7,
          "sd": 4.66
        },
        "js_holograph": {
          "mean": 872.42,
          "sd": 4.16
        },
        "spalding_oberlin": {
          "mean": 2016.33,
          "sd": 25.02
        },
        "pseudo_biblical_sample": {
          "mean": 786.76,
          "sd": 21.17
        }
      }
    },
    "1740_1759": {
      "train_budget_words": 160000,
      "n_docs_pool": 18,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 511.83,
          "sd": 14.74
        },
        "bom_earliest_ctrl": {
          "mean": 537.45,
          "sd": 18.2
        },
        "kjv_1769_control": {
          "mean": 745.99,
          "sd": 33.87
        },
        "prose_19c_control": {
          "mean": 2467.46,
          "sd": 19.15
        },
        "js_holograph": {
          "mean": 846.9,
          "sd": 34.24
        },
        "spalding_oberlin": {
          "mean": 1835.09,
          "sd": 46.38
        },
        "pseudo_biblical_sample": {
          "mean": 1023.92,
          "sd": 69.25
        }
      }
    },
    "1760_1779": {
      "train_budget_words": 160000,
      "n_docs_pool": 19,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 509.36,
          "sd": 16.51
        },
        "bom_earliest_ctrl": {
          "mean": 538.7,
          "sd": 16.7
        },
        "kjv_1769_control": {
          "mean": 699.46,
          "sd": 23.14
        },
        "prose_19c_control": {
          "mean": 2556.47,
          "sd": 50.05
        },
        "js_holograph": {
          "mean": 882.0,
          "sd": 41.69
        },
        "spalding_oberlin": {
          "mean": 1538.58,
          "sd": 42.85
        },
        "pseudo_biblical_sample": {
          "mean": 1046.32,
          "sd": 18.55
        }
      }
    },
    "1780_1799": {
      "train_budget_words": 160000,
      "n_docs_pool": 18,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 757.04,
          "sd": 6.4
        },
        "bom_earliest_ctrl": {
          "mean": 810.53,
          "sd": 6.77
        },
        "kjv_1769_control": {
          "mean": 983.33,
          "sd": 3.8
        },
        "prose_19c_control": {
          "mean": 1947.05,
          "sd": 13.56
        },
        "js_holograph": {
          "mean": 1210.53,
          "sd": 5.26
        },
        "spalding_oberlin": {
          "mean": 1512.63,
          "sd": 5.56
        },
        "pseudo_biblical_sample": {
          "mean": 1234.21,
          "sd": 9.66
        }
      }
    },
    "1800_1855_prose": {
      "train_budget_words": 160000,
      "n_docs_pool": 9,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 614.55,
          "sd": 16.67
        },
        "bom_earliest_ctrl": {
          "mean": 681.01,
          "sd": 3.79
        },
        "kjv_1769_control": {
          "mean": 772.48,
          "sd": 33.95
        },
        "prose_19c_control": {
          "mean": 2195.0,
          "sd": 41.35
        },
        "js_holograph": {
          "mean": 993.84,
          "sd": 21.22
        },
        "spalding_oberlin": {
          "mean": 1508.35,
          "sd": 28.61
        },
        "pseudo_biblical_sample": {
          "mean": 792.37,
          "sd": 20.88
        }
      }
    },
    "pseudo_biblical_1740_1863": {
      "train_budget_words": 160000,
      "n_docs_pool": 20,
      "perplexities": {
        "bom_earliest_raw": {
          "mean": 213.12,
          "sd": 7.75
        },
        "bom_earliest_ctrl": {
          "mean": 256.22,
          "sd": 10.05
        },
        "kjv_1769_control": {
          "mean": 240.3,
          "sd": 4.87
        },
        "prose_19c_control": {
          "mean": 3242.59,
          "sd": 16.18
        },
        "js_holograph": {
          "mean": 1106.09,
          "sd": 44.46
        },
        "spalding_oberlin": {
          "mean": 1755.72,
          "sd": 43.92
        },
        "pseudo_biblical_sample": {
          "mean": 368.74,
          "sd": 1.69
        }
      }
    }
  },
  "best_tcp_bin_summary": {
    "bom_earliest_raw": {
      "best_bin": "1700_1719",
      "min_ppl": 315.63,
      "top_3": [
        [
          "1700_1719",
          315.63
        ],
        [
          "1720_1739",
          337.17
        ],
        [
          "1660_1679",
          352.78
        ]
      ]
    },
    "bom_earliest_ctrl": {
      "best_bin": "1700_1719",
      "min_ppl": 343.08,
      "top_3": [
        [
          "1700_1719",
          343.08
        ],
        [
          "1720_1739",
          369.62
        ],
        [
          "1660_1679",
          381.96
        ]
      ]
    },
    "kjv_1769_control": {
      "best_bin": "1700_1719",
      "min_ppl": 469.86,
      "top_3": [
        [
          "1700_1719",
          469.86
        ],
        [
          "1720_1739",
          498.67
        ],
        [
          "1660_1679",
          537.08
        ]
      ]
    },
    "prose_19c_control": {
      "best_bin": "1780_1799",
      "min_ppl": 1947.05,
      "top_3": [
        [
          "1780_1799",
          1947.05
        ],
        [
          "1740_1759",
          2467.46
        ],
        [
          "1760_1779",
          2556.47
        ]
      ]
    },
    "js_holograph": {
      "best_bin": "1740_1759",
      "min_ppl": 846.9,
      "top_3": [
        [
          "1740_1759",
          846.9
        ],
        [
          "1720_1739",
          872.42
        ],
        [
          "1760_1779",
          882.0
        ]
      ]
    },
    "spalding_oberlin": {
      "best_bin": "1780_1799",
      "min_ppl": 1512.63,
      "top_3": [
        [
          "1780_1799",
          1512.63
        ],
        [
          "1760_1779",
          1538.58
        ],
        [
          "1740_1759",
          1835.09
        ]
      ]
    },
    "pseudo_biblical_sample": {
      "best_bin": "1700_1719",
      "min_ppl": 759.52,
      "top_3": [
        [
          "1700_1719",
          759.52
        ],
        [
          "1720_1739",
          786.76
        ],
        [
          "1660_1679",
          904.51
        ]
      ]
    }
  },
  "eme_syntax_profiles": {
    "bom_earliest_raw": {
      "word_count": 269228,
      "personal_relatives_broad": {
        "who_whom_whose": 259,
        "which": 763,
        "that": 749
      },
      "personal_relatives_broad_total": 1771,
      "personal_relatives_broad_which_share": 0.4308,
      "personal_relatives_broad_who_share": 0.1462,
      "personal_relatives_broad_that_share": 0.4229,
      "personal_relatives_strict": {
        "who_whom_whose": 155,
        "which": 440,
        "that": 544
      },
      "personal_relatives_strict_total": 1139,
      "personal_relatives_strict_which_share": 0.3863,
      "did_total_per10k": 73.54,
      "did_periphrastic_per10k": 60.95,
      "did_periphrastic_count": 1641,
      "cause_that_count": 154,
      "cause_to_count": 131,
      "cause_that_share": 0.5404,
      "eth_verbs_per10k": 40.3,
      "archaic_aux_per10k": 69.94,
      "archaic_pron_per10k": 126.92,
      "hath_vs_has_share": 0.9143,
      "doth_vs_does_share": 0.9533,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.3868
    },
    "bom_earliest_ctrl": {
      "word_count": 240223,
      "personal_relatives_broad": {
        "who_whom_whose": 249,
        "which": 722,
        "that": 702
      },
      "personal_relatives_broad_total": 1673,
      "personal_relatives_broad_which_share": 0.4316,
      "personal_relatives_broad_who_share": 0.1488,
      "personal_relatives_broad_that_share": 0.4196,
      "personal_relatives_strict": {
        "who_whom_whose": 145,
        "which": 415,
        "that": 510
      },
      "personal_relatives_strict_total": 1070,
      "personal_relatives_strict_which_share": 0.3879,
      "did_total_per10k": 81.17,
      "did_periphrastic_per10k": 67.31,
      "did_periphrastic_count": 1617,
      "cause_that_count": 152,
      "cause_to_count": 120,
      "cause_that_share": 0.5588,
      "eth_verbs_per10k": 39.38,
      "archaic_aux_per10k": 68.81,
      "archaic_pron_per10k": 120.3,
      "hath_vs_has_share": 0.9057,
      "doth_vs_does_share": 0.951,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.3946
    },
    "kjv_1769": {
      "word_count": 150000,
      "personal_relatives_broad": {
        "who_whom_whose": 64,
        "which": 104,
        "that": 453
      },
      "personal_relatives_broad_total": 621,
      "personal_relatives_broad_which_share": 0.1675,
      "personal_relatives_broad_who_share": 0.1031,
      "personal_relatives_broad_that_share": 0.7295,
      "personal_relatives_strict": {
        "who_whom_whose": 52,
        "which": 66,
        "that": 219
      },
      "personal_relatives_strict_total": 337,
      "personal_relatives_strict_which_share": 0.1958,
      "did_total_per10k": 12.87,
      "did_periphrastic_per10k": 5.73,
      "did_periphrastic_count": 86,
      "cause_that_count": 2,
      "cause_to_count": 34,
      "cause_that_share": 0.0556,
      "eth_verbs_per10k": 36.47,
      "archaic_aux_per10k": 105.8,
      "archaic_pron_per10k": 288.27,
      "hath_vs_has_share": 1.0,
      "doth_vs_does_share": 1.0,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.2745
    },
    "pseudo_biblical_all": {
      "word_count": 150000,
      "personal_relatives_broad": {
        "who_whom_whose": 328,
        "which": 5,
        "that": 82
      },
      "personal_relatives_broad_total": 415,
      "personal_relatives_broad_which_share": 0.012,
      "personal_relatives_broad_who_share": 0.7904,
      "personal_relatives_broad_that_share": 0.1976,
      "personal_relatives_strict": {
        "who_whom_whose": 207,
        "which": 4,
        "that": 47
      },
      "personal_relatives_strict_total": 258,
      "personal_relatives_strict_which_share": 0.0155,
      "did_total_per10k": 9.73,
      "did_periphrastic_per10k": 5.67,
      "did_periphrastic_count": 85,
      "cause_that_count": 3,
      "cause_to_count": 46,
      "cause_that_share": 0.0612,
      "eth_verbs_per10k": 17.47,
      "archaic_aux_per10k": 13.0,
      "archaic_pron_per10k": 56.87,
      "hath_vs_has_share": 0.4951,
      "doth_vs_does_share": 0.2667,
      "saith_vs_says_share": 0.7143,
      "wherefore_vs_therefore_share": 0.4318
    },
    "prose_19c_all": {
      "word_count": 150000,
      "personal_relatives_broad": {
        "who_whom_whose": 166,
        "which": 4,
        "that": 65
      },
      "personal_relatives_broad_total": 235,
      "personal_relatives_broad_which_share": 0.017,
      "personal_relatives_broad_who_share": 0.7064,
      "personal_relatives_broad_that_share": 0.2766,
      "personal_relatives_strict": {
        "who_whom_whose": 97,
        "which": 1,
        "that": 36
      },
      "personal_relatives_strict_total": 134,
      "personal_relatives_strict_which_share": 0.0075,
      "did_total_per10k": 10.07,
      "did_periphrastic_per10k": 2.13,
      "did_periphrastic_count": 32,
      "cause_that_count": 1,
      "cause_to_count": 21,
      "cause_that_share": 0.0455,
      "eth_verbs_per10k": 14.6,
      "archaic_aux_per10k": 3.2,
      "archaic_pron_per10k": 18.73,
      "hath_vs_has_share": 0.0072,
      "doth_vs_does_share": 0.0385,
      "saith_vs_says_share": 0.0,
      "wherefore_vs_therefore_share": 0.1429
    },
    "js_holograph": {
      "word_count": 5425,
      "personal_relatives_broad": {
        "who_whom_whose": 12,
        "which": 1,
        "that": 4
      },
      "personal_relatives_broad_total": 17,
      "personal_relatives_broad_which_share": 0.0588,
      "personal_relatives_broad_who_share": 0.7059,
      "personal_relatives_broad_that_share": 0.2353,
      "personal_relatives_strict": {
        "who_whom_whose": 10,
        "which": 1,
        "that": 1
      },
      "personal_relatives_strict_total": 12,
      "personal_relatives_strict_which_share": 0.0833,
      "did_total_per10k": 1.84,
      "did_periphrastic_per10k": 0.0,
      "did_periphrastic_count": 0,
      "cause_that_count": 1,
      "cause_to_count": 0,
      "cause_that_share": 1.0,
      "eth_verbs_per10k": 16.59,
      "archaic_aux_per10k": 1.84,
      "archaic_pron_per10k": 16.59,
      "hath_vs_has_share": 0.0,
      "doth_vs_does_share": 1.0,
      "saith_vs_says_share": 0.0,
      "wherefore_vs_therefore_share": 0.0
    },
    "spalding": {
      "word_count": 25000,
      "personal_relatives_broad": {
        "who_whom_whose": 40,
        "which": 2,
        "that": 4
      },
      "personal_relatives_broad_total": 46,
      "personal_relatives_broad_which_share": 0.0435,
      "personal_relatives_broad_who_share": 0.8696,
      "personal_relatives_broad_that_share": 0.087,
      "personal_relatives_strict": {
        "who_whom_whose": 21,
        "which": 1,
        "that": 3
      },
      "personal_relatives_strict_total": 25,
      "personal_relatives_strict_which_share": 0.04,
      "did_total_per10k": 4.4,
      "did_periphrastic_per10k": 0.4,
      "did_periphrastic_count": 1,
      "cause_that_count": 0,
      "cause_to_count": 6,
      "cause_that_share": 0.0,
      "eth_verbs_per10k": 0.0,
      "archaic_aux_per10k": 7.2,
      "archaic_pron_per10k": 22.4,
      "hath_vs_has_share": 0.2174,
      "doth_vs_does_share": 0.0,
      "saith_vs_says_share": 0.0312,
      "wherefore_vs_therefore_share": 0.0
    },
    "tcp_1500_1519": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 6,
        "which": 0,
        "that": 55
      },
      "personal_relatives_broad_total": 61,
      "personal_relatives_broad_which_share": 0.0,
      "personal_relatives_broad_who_share": 0.0984,
      "personal_relatives_broad_that_share": 0.9016,
      "personal_relatives_strict": {
        "who_whom_whose": 6,
        "which": 0,
        "that": 36
      },
      "personal_relatives_strict_total": 42,
      "personal_relatives_strict_which_share": 0.0,
      "did_total_per10k": 0.0,
      "did_periphrastic_per10k": 0.0,
      "did_periphrastic_count": 0,
      "cause_that_count": 14,
      "cause_to_count": 22,
      "cause_that_share": 0.3889,
      "eth_verbs_per10k": 77.33,
      "archaic_aux_per10k": 29.67,
      "archaic_pron_per10k": 74.92,
      "hath_vs_has_share": 0.9096,
      "doth_vs_does_share": 0.9892,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.0
    },
    "tcp_1520_1539": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 25,
        "which": 15,
        "that": 97
      },
      "personal_relatives_broad_total": 137,
      "personal_relatives_broad_which_share": 0.1095,
      "personal_relatives_broad_who_share": 0.1825,
      "personal_relatives_broad_that_share": 0.708,
      "personal_relatives_strict": {
        "who_whom_whose": 21,
        "which": 12,
        "that": 76
      },
      "personal_relatives_strict_total": 109,
      "personal_relatives_strict_which_share": 0.1101,
      "did_total_per10k": 1.75,
      "did_periphrastic_per10k": 1.42,
      "did_periphrastic_count": 17,
      "cause_that_count": 10,
      "cause_to_count": 24,
      "cause_that_share": 0.2941,
      "eth_verbs_per10k": 72.08,
      "archaic_aux_per10k": 43.92,
      "archaic_pron_per10k": 67.0,
      "hath_vs_has_share": 1.0,
      "doth_vs_does_share": 1.0,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 1.0
    },
    "tcp_1540_1559": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 22,
        "which": 9,
        "that": 99
      },
      "personal_relatives_broad_total": 130,
      "personal_relatives_broad_which_share": 0.0692,
      "personal_relatives_broad_who_share": 0.1692,
      "personal_relatives_broad_that_share": 0.7615,
      "personal_relatives_strict": {
        "who_whom_whose": 17,
        "which": 8,
        "that": 72
      },
      "personal_relatives_strict_total": 97,
      "personal_relatives_strict_which_share": 0.0825,
      "did_total_per10k": 2.42,
      "did_periphrastic_per10k": 1.42,
      "did_periphrastic_count": 17,
      "cause_that_count": 20,
      "cause_to_count": 46,
      "cause_that_share": 0.303,
      "eth_verbs_per10k": 75.08,
      "archaic_aux_per10k": 31.33,
      "archaic_pron_per10k": 65.92,
      "hath_vs_has_share": 1.0,
      "doth_vs_does_share": 1.0,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.3514
    },
    "tcp_1560_1579": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 37,
        "which": 32,
        "that": 134
      },
      "personal_relatives_broad_total": 203,
      "personal_relatives_broad_which_share": 0.1576,
      "personal_relatives_broad_who_share": 0.1823,
      "personal_relatives_broad_that_share": 0.6601,
      "personal_relatives_strict": {
        "who_whom_whose": 31,
        "which": 24,
        "that": 100
      },
      "personal_relatives_strict_total": 155,
      "personal_relatives_strict_which_share": 0.1548,
      "did_total_per10k": 11.75,
      "did_periphrastic_per10k": 8.5,
      "did_periphrastic_count": 102,
      "cause_that_count": 14,
      "cause_to_count": 35,
      "cause_that_share": 0.2857,
      "eth_verbs_per10k": 68.58,
      "archaic_aux_per10k": 29.83,
      "archaic_pron_per10k": 18.17,
      "hath_vs_has_share": 0.9906,
      "doth_vs_does_share": 1.0,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.2093
    },
    "tcp_1580_1599": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 87,
        "which": 48,
        "that": 134
      },
      "personal_relatives_broad_total": 269,
      "personal_relatives_broad_which_share": 0.1784,
      "personal_relatives_broad_who_share": 0.3234,
      "personal_relatives_broad_that_share": 0.4981,
      "personal_relatives_strict": {
        "who_whom_whose": 61,
        "which": 25,
        "that": 84
      },
      "personal_relatives_strict_total": 170,
      "personal_relatives_strict_which_share": 0.1471,
      "did_total_per10k": 12.5,
      "did_periphrastic_per10k": 7.42,
      "did_periphrastic_count": 89,
      "cause_that_count": 18,
      "cause_to_count": 56,
      "cause_that_share": 0.2432,
      "eth_verbs_per10k": 75.17,
      "archaic_aux_per10k": 39.83,
      "archaic_pron_per10k": 26.17,
      "hath_vs_has_share": 0.9948,
      "doth_vs_does_share": 1.0,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.1288
    },
    "tcp_1600_1619": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 90,
        "which": 29,
        "that": 100
      },
      "personal_relatives_broad_total": 219,
      "personal_relatives_broad_which_share": 0.1324,
      "personal_relatives_broad_who_share": 0.411,
      "personal_relatives_broad_that_share": 0.4566,
      "personal_relatives_strict": {
        "who_whom_whose": 79,
        "which": 18,
        "that": 68
      },
      "personal_relatives_strict_total": 165,
      "personal_relatives_strict_which_share": 0.1091,
      "did_total_per10k": 10.0,
      "did_periphrastic_per10k": 4.92,
      "did_periphrastic_count": 59,
      "cause_that_count": 11,
      "cause_to_count": 46,
      "cause_that_share": 0.193,
      "eth_verbs_per10k": 87.67,
      "archaic_aux_per10k": 56.33,
      "archaic_pron_per10k": 88.08,
      "hath_vs_has_share": 0.996,
      "doth_vs_does_share": 1.0,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.1172
    },
    "tcp_1620_1639": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 99,
        "which": 29,
        "that": 99
      },
      "personal_relatives_broad_total": 227,
      "personal_relatives_broad_which_share": 0.1278,
      "personal_relatives_broad_who_share": 0.4361,
      "personal_relatives_broad_that_share": 0.4361,
      "personal_relatives_strict": {
        "who_whom_whose": 82,
        "which": 18,
        "that": 64
      },
      "personal_relatives_strict_total": 164,
      "personal_relatives_strict_which_share": 0.1098,
      "did_total_per10k": 15.42,
      "did_periphrastic_per10k": 8.17,
      "did_periphrastic_count": 98,
      "cause_that_count": 4,
      "cause_to_count": 47,
      "cause_that_share": 0.0784,
      "eth_verbs_per10k": 53.75,
      "archaic_aux_per10k": 48.17,
      "archaic_pron_per10k": 39.5,
      "hath_vs_has_share": 1.0,
      "doth_vs_does_share": 0.94,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.046
    },
    "tcp_1640_1659": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 114,
        "which": 25,
        "that": 203
      },
      "personal_relatives_broad_total": 342,
      "personal_relatives_broad_which_share": 0.0731,
      "personal_relatives_broad_who_share": 0.3333,
      "personal_relatives_broad_that_share": 0.5936,
      "personal_relatives_strict": {
        "who_whom_whose": 73,
        "which": 21,
        "that": 115
      },
      "personal_relatives_strict_total": 209,
      "personal_relatives_strict_which_share": 0.1005,
      "did_total_per10k": 9.75,
      "did_periphrastic_per10k": 4.33,
      "did_periphrastic_count": 52,
      "cause_that_count": 13,
      "cause_to_count": 36,
      "cause_that_share": 0.2653,
      "eth_verbs_per10k": 52.92,
      "archaic_aux_per10k": 47.25,
      "archaic_pron_per10k": 35.0,
      "hath_vs_has_share": 0.9824,
      "doth_vs_does_share": 0.9826,
      "saith_vs_says_share": 1.0,
      "wherefore_vs_therefore_share": 0.1296
    },
    "tcp_1660_1679": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 90,
        "which": 37,
        "that": 245
      },
      "personal_relatives_broad_total": 372,
      "personal_relatives_broad_which_share": 0.0995,
      "personal_relatives_broad_who_share": 0.2419,
      "personal_relatives_broad_that_share": 0.6586,
      "personal_relatives_strict": {
        "who_whom_whose": 53,
        "which": 28,
        "that": 150
      },
      "personal_relatives_strict_total": 231,
      "personal_relatives_strict_which_share": 0.1212,
      "did_total_per10k": 12.92,
      "did_periphrastic_per10k": 5.5,
      "did_periphrastic_count": 66,
      "cause_that_count": 15,
      "cause_to_count": 38,
      "cause_that_share": 0.283,
      "eth_verbs_per10k": 17.92,
      "archaic_aux_per10k": 62.75,
      "archaic_pron_per10k": 39.42,
      "hath_vs_has_share": 0.8939,
      "doth_vs_does_share": 0.8358,
      "saith_vs_says_share": 0.895,
      "wherefore_vs_therefore_share": 0.0247
    },
    "tcp_1680_1699": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 95,
        "which": 45,
        "that": 206
      },
      "personal_relatives_broad_total": 346,
      "personal_relatives_broad_which_share": 0.1301,
      "personal_relatives_broad_who_share": 0.2746,
      "personal_relatives_broad_that_share": 0.5954,
      "personal_relatives_strict": {
        "who_whom_whose": 67,
        "which": 35,
        "that": 121
      },
      "personal_relatives_strict_total": 223,
      "personal_relatives_strict_which_share": 0.157,
      "did_total_per10k": 14.67,
      "did_periphrastic_per10k": 6.5,
      "did_periphrastic_count": 78,
      "cause_that_count": 10,
      "cause_to_count": 42,
      "cause_that_share": 0.1923,
      "eth_verbs_per10k": 19.25,
      "archaic_aux_per10k": 40.17,
      "archaic_pron_per10k": 25.42,
      "hath_vs_has_share": 0.8456,
      "doth_vs_does_share": 0.8356,
      "saith_vs_says_share": 0.5738,
      "wherefore_vs_therefore_share": 0.0565
    },
    "tcp_1700_1719": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 191,
        "which": 40,
        "that": 240
      },
      "personal_relatives_broad_total": 471,
      "personal_relatives_broad_which_share": 0.0849,
      "personal_relatives_broad_who_share": 0.4055,
      "personal_relatives_broad_that_share": 0.5096,
      "personal_relatives_strict": {
        "who_whom_whose": 144,
        "which": 25,
        "that": 162
      },
      "personal_relatives_strict_total": 331,
      "personal_relatives_strict_which_share": 0.0755,
      "did_total_per10k": 14.42,
      "did_periphrastic_per10k": 6.92,
      "did_periphrastic_count": 83,
      "cause_that_count": 7,
      "cause_to_count": 51,
      "cause_that_share": 0.1207,
      "eth_verbs_per10k": 18.0,
      "archaic_aux_per10k": 31.08,
      "archaic_pron_per10k": 33.5,
      "hath_vs_has_share": 0.4092,
      "doth_vs_does_share": 0.3698,
      "saith_vs_says_share": 0.7333,
      "wherefore_vs_therefore_share": 0.0794
    },
    "tcp_1720_1739": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 135,
        "which": 34,
        "that": 216
      },
      "personal_relatives_broad_total": 385,
      "personal_relatives_broad_which_share": 0.0883,
      "personal_relatives_broad_who_share": 0.3506,
      "personal_relatives_broad_that_share": 0.561,
      "personal_relatives_strict": {
        "who_whom_whose": 79,
        "which": 25,
        "that": 140
      },
      "personal_relatives_strict_total": 244,
      "personal_relatives_strict_which_share": 0.1025,
      "did_total_per10k": 10.83,
      "did_periphrastic_per10k": 3.75,
      "did_periphrastic_count": 45,
      "cause_that_count": 3,
      "cause_to_count": 20,
      "cause_that_share": 0.1304,
      "eth_verbs_per10k": 12.25,
      "archaic_aux_per10k": 11.33,
      "archaic_pron_per10k": 40.5,
      "hath_vs_has_share": 0.1779,
      "doth_vs_does_share": 0.3538,
      "saith_vs_says_share": 0.0814,
      "wherefore_vs_therefore_share": 0.0284
    },
    "tcp_1740_1759": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 167,
        "which": 20,
        "that": 92
      },
      "personal_relatives_broad_total": 279,
      "personal_relatives_broad_which_share": 0.0717,
      "personal_relatives_broad_who_share": 0.5986,
      "personal_relatives_broad_that_share": 0.3297,
      "personal_relatives_strict": {
        "who_whom_whose": 75,
        "which": 13,
        "that": 45
      },
      "personal_relatives_strict_total": 133,
      "personal_relatives_strict_which_share": 0.0977,
      "did_total_per10k": 7.5,
      "did_periphrastic_per10k": 1.92,
      "did_periphrastic_count": 23,
      "cause_that_count": 5,
      "cause_to_count": 23,
      "cause_that_share": 0.1786,
      "eth_verbs_per10k": 7.33,
      "archaic_aux_per10k": 4.5,
      "archaic_pron_per10k": 3.67,
      "hath_vs_has_share": 0.109,
      "doth_vs_does_share": 0.0625,
      "saith_vs_says_share": 0.0,
      "wherefore_vs_therefore_share": 0.0471
    },
    "tcp_1760_1779": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 192,
        "which": 11,
        "that": 107
      },
      "personal_relatives_broad_total": 310,
      "personal_relatives_broad_which_share": 0.0355,
      "personal_relatives_broad_who_share": 0.6194,
      "personal_relatives_broad_that_share": 0.3452,
      "personal_relatives_strict": {
        "who_whom_whose": 69,
        "which": 5,
        "that": 60
      },
      "personal_relatives_strict_total": 134,
      "personal_relatives_strict_which_share": 0.0373,
      "did_total_per10k": 5.08,
      "did_periphrastic_per10k": 1.58,
      "did_periphrastic_count": 19,
      "cause_that_count": 9,
      "cause_to_count": 28,
      "cause_that_share": 0.2432,
      "eth_verbs_per10k": 2.75,
      "archaic_aux_per10k": 5.25,
      "archaic_pron_per10k": 22.67,
      "hath_vs_has_share": 0.0665,
      "doth_vs_does_share": 0.1429,
      "saith_vs_says_share": 0.3103,
      "wherefore_vs_therefore_share": 0.0769
    },
    "tcp_1780_1799": {
      "word_count": 120000,
      "personal_relatives_broad": {
        "who_whom_whose": 131,
        "which": 15,
        "that": 20
      },
      "personal_relatives_broad_total": 166,
      "personal_relatives_broad_which_share": 0.0904,
      "personal_relatives_broad_who_share": 0.7892,
      "personal_relatives_broad_that_share": 0.1205,
      "personal_relatives_strict": {
        "who_whom_whose": 47,
        "which": 6,
        "that": 7
      },
      "personal_relatives_strict_total": 60,
      "personal_relatives_strict_which_share": 0.1,
      "did_total_per10k": 2.25,
      "did_periphrastic_per10k": 0.33,
      "did_periphrastic_count": 4,
      "cause_that_count": 7,
      "cause_to_count": 24,
      "cause_that_share": 0.2258,
      "eth_verbs_per10k": 1.17,
      "archaic_aux_per10k": 2.92,
      "archaic_pron_per10k": 7.42,
      "hath_vs_has_share": 0.0463,
      "doth_vs_does_share": 0.0962,
      "saith_vs_says_share": 0.0,
      "wherefore_vs_therefore_share": 0.0204
    }
  }
}
```

## 4. Falsification & Confounders
- Vocabulary & topic similarity (religious/sermon register vs. secular treatises) heavily influences word 3-gram perplexity; matching against the 1740-1863 pseudo-biblical bin explicitly tests whether biblical pastiche explains apparent EME affinity.
- Spelling normalization differs between 16th-century EEBO-TCP (early spelling variants like 'vnto', 'iou', 'euery') and modernized 1829/1769 editions; syntactic diagnostics (periphrastic did, personal which, finite cause) complement surface n-gram perplexity.
- Perplexity curves reflect the *mean* linguistic similarity across the whole text, not whether isolated archaisms represent original EME vs. KJV-influenced register.
