# Experiment 4: Open-Set Multi-Feature Attribution & Pseudo-Biblical Register Stress Test

## 1. Exact Dataset & Preprocessing State
```json
{
  "primary_bom": "Skousen Earliest Text (2000-word non-overlapping chunks)",
  "pipelines": [
    "raw (Pipeline A)",
    "controlled KJV+formula masked (Pipeline B)"
  ],
  "features": [
    "MFW-200",
    "Char 4-grams (top 500, zero-punct)",
    "Rare word 4-grams (doc DF 2..5)"
  ],
  "impostor_pool": "Cooper, Irving, Hawthorne, Melville, Emerson, Longfellow, Dickens (+ pseudo-biblical in register-control condition)"
}
```

## 2. Control-Group Sanity Check
```json
{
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
```

## 3. Primary Results
```json
{
  "raw": {
    "cosine_delta_without_pb": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7441,
        "cowdery": 0.9802,
        "joseph_smith_holograph": 0.9921,
        "phelps": 0.9935,
        "ethan_smith": 1.0581,
        "rigdon_early": 1.0885,
        "spalding": 1.1199,
        "pratt": 1.2416
      },
      "cutoff": 1.2745,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.8955,
        "cowdery": 0.0597,
        "spalding": 0.0224,
        "ethan_smith": 0.0224
      }
    },
    "cosine_delta_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "kjv_1769": 0.785,
        "joseph_smith_dictated": 0.7963,
        "pseudo_biblical": 0.8567,
        "cowdery": 1.036,
        "joseph_smith_holograph": 1.0463,
        "phelps": 1.0464,
        "rigdon_early": 1.1084,
        "ethan_smith": 1.1219,
        "spalding": 1.1632,
        "pratt": 1.3043
      },
      "cutoff": 1.0779,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.3881,
        "pseudo_biblical": 0.306,
        "kjv_1769": 0.291,
        "cowdery": 0.0075,
        "joseph_smith_holograph": 0.0075
      }
    },
    "cosine_delta_char4_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "kjv_1769": 0.7656,
        "joseph_smith_dictated": 0.783,
        "pseudo_biblical": 0.846,
        "phelps": 1.0009,
        "cowdery": 1.0173,
        "joseph_smith_holograph": 1.0434,
        "ethan_smith": 1.099,
        "rigdon_early": 1.1074,
        "spalding": 1.1939,
        "pratt": 1.3261
      },
      "cutoff": 1.1151
    },
    "general_impostors_without_pb": {
      "cowdery": {
        "mean": 0.4134,
        "median": 0.425,
        "p90": 0.5625,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.375,
          0.425,
          0.588,
          0.425,
          0.525,
          0.525,
          0.512,
          0.562,
          0.55,
          0.312,
          0.463,
          0.237,
          0.4,
          0.275,
          0.5,
          0.55,
          0.575,
          0.312,
          0.338,
          0.25,
          0.487,
          0.3,
          0.412,
          0.237,
          0.338,
          0.325,
          0.287,
          0.438,
          0.425,
          0.475,
          0.537,
          0.425,
          0.275,
          0.287,
          0.562,
          0.3,
          0.575,
          0.25,
          0.525,
          0.375
        ]
      },
      "ethan_smith": {
        "mean": 0.3556,
        "median": 0.2937,
        "p90": 0.5762,
        "frac_ge_0_6": 0.075,
        "scores": [
          0.2,
          0.163,
          0.713,
          0.362,
          0.163,
          0.55,
          0.362,
          0.762,
          0.588,
          0.287,
          0.325,
          0.287,
          0.463,
          0.287,
          0.537,
          0.463,
          0.287,
          0.3,
          0.512,
          0.412,
          0.637,
          0.1,
          0.237,
          0.287,
          0.237,
          0.275,
          0.225,
          0.275,
          0.3,
          0.275,
          0.575,
          0.45,
          0.175,
          0.075,
          0.487,
          0.263,
          0.463,
          0.175,
          0.287,
          0.4
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.6956,
        "median": 0.7562,
        "p90": 0.9137,
        "frac_ge_0_6": 0.675,
        "scores": [
          0.588,
          0.525,
          0.938,
          0.738,
          0.863,
          0.738,
          0.75,
          0.963,
          0.887,
          0.537,
          0.65,
          0.713,
          0.787,
          0.412,
          0.863,
          0.55,
          0.875,
          0.887,
          0.5,
          0.812,
          0.787,
          0.787,
          0.762,
          0.475,
          0.412,
          0.338,
          0.3,
          0.425,
          0.625,
          0.787,
          0.838,
          0.637,
          0.912,
          0.787,
          0.925,
          0.425,
          0.938,
          0.388,
          0.875,
          0.825
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.3862,
        "median": 0.3313,
        "p90": 0.8013,
        "frac_ge_0_6": 0.2,
        "scores": [
          0.175,
          0.263,
          0.3,
          0.438,
          0.425,
          0.463,
          0.225,
          0.825,
          0.925,
          0.425,
          0.1,
          0.35,
          0.338,
          0.2,
          0.3,
          0.113,
          0.688,
          0.325,
          0.163,
          0.362,
          0.425,
          0.688,
          0.8,
          0.15,
          0.237,
          0.138,
          0.188,
          0.1,
          0.263,
          0.425,
          0.525,
          0.175,
          0.838,
          0.4,
          0.4,
          0.263,
          0.75,
          0.188,
          0.287,
          0.812
        ]
      },
      "phelps": {
        "mean": 0.4569,
        "median": 0.375,
        "p90": 0.84,
        "frac_ge_0_6": 0.375,
        "scores": [
          0.237,
          0.25,
          0.95,
          0.312,
          0.55,
          0.963,
          0.863,
          0.95,
          0.713,
          0.762,
          0.15,
          0.212,
          0.688,
          0.062,
          0.362,
          0.325,
          0.662,
          0.3,
          0.1,
          0.35,
          0.812,
          0.475,
          0.625,
          0.362,
          0.163,
          0.075,
          0.113,
          0.1,
          0.388,
          0.388,
          0.388,
          0.163,
          0.725,
          0.225,
          0.662,
          0.35,
          0.838,
          0.113,
          0.787,
          0.762
        ]
      },
      "pratt": {
        "mean": 0.2472,
        "median": 0.2313,
        "p90": 0.3788,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.1,
          0.25,
          0.375,
          0.2,
          0.225,
          0.412,
          0.325,
          0.45,
          0.412,
          0.1,
          0.212,
          0.225,
          0.25,
          0.287,
          0.312,
          0.338,
          0.237,
          0.138,
          0.2,
          0.275,
          0.45,
          0.163,
          0.125,
          0.175,
          0.212,
          0.212,
          0.188,
          0.263,
          0.325,
          0.2,
          0.25,
          0.125,
          0.175,
          0.113,
          0.338,
          0.175,
          0.325,
          0.163,
          0.325,
          0.263
        ]
      },
      "rigdon_early": {
        "mean": 0.2572,
        "median": 0.2188,
        "p90": 0.4625,
        "frac_ge_0_6": 0.025,
        "scores": [
          0.113,
          0.05,
          0.588,
          0.275,
          0.287,
          0.45,
          0.338,
          0.6,
          0.463,
          0.225,
          0.212,
          0.15,
          0.212,
          0.15,
          0.188,
          0.15,
          0.325,
          0.287,
          0.075,
          0.212,
          0.35,
          0.188,
          0.325,
          0.212,
          0.0,
          0.0,
          0.287,
          0.075,
          0.125,
          0.325,
          0.438,
          0.212,
          0.212,
          0.1,
          0.412,
          0.263,
          0.463,
          0.037,
          0.375,
          0.537
        ]
      },
      "spalding": {
        "mean": 0.1537,
        "median": 0.1375,
        "p90": 0.2625,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.175,
          0.075,
          0.138,
          0.113,
          0.138,
          0.15,
          0.163,
          0.087,
          0.125,
          0.037,
          0.25,
          0.263,
          0.225,
          0.338,
          0.138,
          0.312,
          0.013,
          0.15,
          0.562,
          0.263,
          0.175,
          0.025,
          0.1,
          0.2,
          0.263,
          0.25,
          0.188,
          0.113,
          0.113,
          0.05,
          0.138,
          0.2,
          0.125,
          0.037,
          0.05,
          0.087,
          0.037,
          0.138,
          0.05,
          0.1
        ]
      }
    },
    "general_impostors_with_pb_and_kjv": {
      "cowdery": {
        "mean": 0.1559,
        "median": 0.1562,
        "p90": 0.24,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.175,
          0.1,
          0.188,
          0.175,
          0.263,
          0.225,
          0.1,
          0.325,
          0.188,
          0.212,
          0.225,
          0.075,
          0.062,
          0.025,
          0.125,
          0.188,
          0.2,
          0.125,
          0.3,
          0.062,
          0.075,
          0.138,
          0.225,
          0.1,
          0.1,
          0.113,
          0.125,
          0.212,
          0.087,
          0.113,
          0.188,
          0.237,
          0.188,
          0.062,
          0.087,
          0.175,
          0.188,
          0.125,
          0.263,
          0.1
        ]
      },
      "ethan_smith": {
        "mean": 0.0775,
        "median": 0.075,
        "p90": 0.1625,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.013,
          0.037,
          0.2,
          0.075,
          0.075,
          0.225,
          0.1,
          0.188,
          0.163,
          0.087,
          0.05,
          0.013,
          0.087,
          0.05,
          0.05,
          0.1,
          0.087,
          0.075,
          0.138,
          0.062,
          0.125,
          0.037,
          0.025,
          0.025,
          0.05,
          0.087,
          0.062,
          0.1,
          0.013,
          0.025,
          0.163,
          0.113,
          0.0,
          0.062,
          0.075,
          0.1,
          0.013,
          0.025,
          0.05,
          0.075
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.4291,
        "median": 0.4375,
        "p90": 0.7025,
        "frac_ge_0_6": 0.3,
        "scores": [
          0.338,
          0.263,
          0.487,
          0.287,
          0.725,
          0.625,
          0.45,
          0.75,
          0.738,
          0.425,
          0.438,
          0.412,
          0.425,
          0.125,
          0.438,
          0.212,
          0.688,
          0.625,
          0.263,
          0.225,
          0.438,
          0.637,
          0.525,
          0.15,
          0.225,
          0.025,
          0.163,
          0.163,
          0.425,
          0.537,
          0.562,
          0.188,
          0.775,
          0.613,
          0.637,
          0.2,
          0.625,
          0.138,
          0.7,
          0.5
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.1322,
        "median": 0.075,
        "p90": 0.3413,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.05,
          0.113,
          0.062,
          0.037,
          0.237,
          0.125,
          0.037,
          0.113,
          0.3,
          0.188,
          0.013,
          0.05,
          0.062,
          0.037,
          0.025,
          0.025,
          0.263,
          0.125,
          0.025,
          0.075,
          0.125,
          0.475,
          0.475,
          0.013,
          0.05,
          0.025,
          0.062,
          0.025,
          0.075,
          0.125,
          0.212,
          0.037,
          0.525,
          0.125,
          0.113,
          0.087,
          0.338,
          0.037,
          0.025,
          0.375
        ]
      },
      "phelps": {
        "mean": 0.1781,
        "median": 0.1063,
        "p90": 0.4275,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.062,
          0.062,
          0.425,
          0.062,
          0.45,
          0.588,
          0.1,
          0.5,
          0.225,
          0.537,
          0.013,
          0.037,
          0.075,
          0.013,
          0.025,
          0.062,
          0.287,
          0.113,
          0.0,
          0.075,
          0.212,
          0.287,
          0.4,
          0.087,
          0.062,
          0.0,
          0.013,
          0.013,
          0.175,
          0.15,
          0.188,
          0.013,
          0.312,
          0.062,
          0.138,
          0.15,
          0.375,
          0.0,
          0.4,
          0.375
        ]
      },
      "pratt": {
        "mean": 0.0753,
        "median": 0.0688,
        "p90": 0.1138,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.013,
          0.075,
          0.113,
          0.125,
          0.087,
          0.138,
          0.087,
          0.125,
          0.1,
          0.037,
          0.075,
          0.037,
          0.05,
          0.037,
          0.062,
          0.087,
          0.05,
          0.05,
          0.062,
          0.013,
          0.1,
          0.05,
          0.075,
          0.087,
          0.037,
          0.113,
          0.087,
          0.062,
          0.1,
          0.062,
          0.062,
          0.05,
          0.087,
          0.075,
          0.05,
          0.062,
          0.225,
          0.025,
          0.113,
          0.062
        ]
      },
      "pseudo_biblical": {
        "mean": 0.2838,
        "median": 0.275,
        "p90": 0.35,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.375,
          0.263,
          0.312,
          0.35,
          0.275,
          0.212,
          0.287,
          0.3,
          0.312,
          0.212,
          0.325,
          0.25,
          0.412,
          0.275,
          0.325,
          0.275,
          0.35,
          0.275,
          0.375,
          0.338,
          0.275,
          0.2,
          0.275,
          0.263,
          0.3,
          0.212,
          0.212,
          0.263,
          0.287,
          0.3,
          0.338,
          0.225,
          0.263,
          0.287,
          0.338,
          0.263,
          0.3,
          0.188,
          0.25,
          0.212
        ]
      },
      "rigdon_early": {
        "mean": 0.0966,
        "median": 0.0812,
        "p90": 0.1888,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.025,
          0.0,
          0.138,
          0.087,
          0.175,
          0.3,
          0.163,
          0.3,
          0.163,
          0.138,
          0.087,
          0.075,
          0.025,
          0.025,
          0.013,
          0.037,
          0.125,
          0.175,
          0.0,
          0.013,
          0.113,
          0.138,
          0.138,
          0.037,
          0.0,
          0.0,
          0.163,
          0.013,
          0.037,
          0.062,
          0.163,
          0.062,
          0.125,
          0.0,
          0.062,
          0.062,
          0.2,
          0.0,
          0.237,
          0.188
        ]
      },
      "spalding": {
        "mean": 0.0284,
        "median": 0.0125,
        "p90": 0.0775,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.0,
          0.0,
          0.013,
          0.025,
          0.025,
          0.013,
          0.025,
          0.0,
          0.013,
          0.0,
          0.013,
          0.0,
          0.0,
          0.037,
          0.0,
          0.163,
          0.013,
          0.025,
          0.113,
          0.025,
          0.025,
          0.0,
          0.013,
          0.062,
          0.075,
          0.15,
          0.1,
          0.0,
          0.013,
          0.037,
          0.025,
          0.062,
          0.0,
          0.013,
          0.0,
          0.025,
          0.0,
          0.0,
          0.013,
          0.025
        ]
      },
      "kjv_1769": {
        "mean": 0.4431,
        "median": 0.4313,
        "p90": 0.6163,
        "frac_ge_0_6": 0.15,
        "scores": [
          0.55,
          0.362,
          0.675,
          0.425,
          0.562,
          0.7,
          0.738,
          0.613,
          0.287,
          0.438,
          0.388,
          0.412,
          0.55,
          0.263,
          0.375,
          0.188,
          0.588,
          0.45,
          0.338,
          0.487,
          0.438,
          0.45,
          0.588,
          0.212,
          0.225,
          0.237,
          0.225,
          0.325,
          0.325,
          0.362,
          0.562,
          0.362,
          0.588,
          0.412,
          0.6,
          0.4,
          0.475,
          0.325,
          0.65,
          0.575
        ]
      }
    },
    "bayesian_prior_sensitivity": [
      {
        "prior_unknown": 0.05,
        "mean_posterior": {
          "cowdery": 0.0072,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2437,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1968,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5522
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2463,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.194,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5522
        }
      },
      {
        "prior_unknown": 0.1,
        "mean_posterior": {
          "cowdery": 0.0072,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2437,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1946,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5544
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2463,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.194,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5522
        }
      },
      {
        "prior_unknown": 0.25,
        "mean_posterior": {
          "cowdery": 0.0072,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2434,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1911,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5582
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2463,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1866,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5597
        }
      },
      {
        "prior_unknown": 0.5,
        "mean_posterior": {
          "cowdery": 0.0072,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2428,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.187,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.563
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2463,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1866,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5597
        }
      },
      {
        "prior_unknown": 0.75,
        "mean_posterior": {
          "cowdery": 0.0072,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2412,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1822,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5694
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2463,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1791,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5672
        }
      },
      {
        "prior_unknown": 0.9,
        "mean_posterior": {
          "cowdery": 0.0072,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.238,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1765,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5783
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2463,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1791,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5672
        }
      }
    ],
    "rare_4gram_reuse": {
      "bom_rare_4gram_types": 40387,
      "by_class": {
        "joseph_smith_dictated": {
          "words": 102000,
          "shared_rare_4grams": 4142,
          "docs": 1,
          "shared_per_10k_words": 406.078
        },
        "phelps": {
          "words": 3613,
          "shared_rare_4grams": 119,
          "docs": 1,
          "shared_per_10k_words": 329.366
        },
        "kjv_1769": {
          "words": 750755,
          "shared_rare_4grams": 23691,
          "docs": 55,
          "shared_per_10k_words": 315.562
        },
        "cowdery": {
          "words": 20000,
          "shared_rare_4grams": 477,
          "docs": 1,
          "shared_per_10k_words": 238.5
        },
        "pratt": {
          "words": 277958,
          "shared_rare_4grams": 6021,
          "docs": 4,
          "shared_per_10k_words": 216.615
        },
        "rigdon_early": {
          "words": 5531,
          "shared_rare_4grams": 82,
          "docs": 1,
          "shared_per_10k_words": 148.255
        },
        "pseudo_biblical": {
          "words": 577535,
          "shared_rare_4grams": 6968,
          "docs": 14,
          "shared_per_10k_words": 120.651
        },
        "joseph_smith_holograph": {
          "words": 6000,
          "shared_rare_4grams": 66,
          "docs": 1,
          "shared_per_10k_words": 110.0
        },
        "ethan_smith": {
          "words": 53579,
          "shared_rare_4grams": 497,
          "docs": 1,
          "shared_per_10k_words": 92.76
        },
        "spalding": {
          "words": 36000,
          "shared_rare_4grams": 153,
          "docs": 1,
          "shared_per_10k_words": 42.5
        },
        "fed_madison": {
          "words": 29463,
          "shared_rare_4grams": 71,
          "docs": 14,
          "shared_per_10k_words": 24.098
        },
        "impostor_irving": {
          "words": 251711,
          "shared_rare_4grams": 594,
          "docs": 2,
          "shared_per_10k_words": 23.598
        },
        "impostor_cooper": {
          "words": 322000,
          "shared_rare_4grams": 743,
          "docs": 2,
          "shared_per_10k_words": 23.075
        },
        "twain_modern": {
          "words": 269345,
          "shared_rare_4grams": 588,
          "docs": 2,
          "shared_per_10k_words": 21.831
        },
        "twain_archaic_pastiche": {
          "words": 70000,
          "shared_rare_4grams": 151,
          "docs": 1,
          "shared_per_10k_words": 21.571
        },
        "impostor_emerson": {
          "words": 74000,
          "shared_rare_4grams": 154,
          "docs": 1,
          "shared_per_10k_words": 20.811
        },
        "fed_disputed": {
          "words": 21176,
          "shared_rare_4grams": 44,
          "docs": 11,
          "shared_per_10k_words": 20.778
        },
        "fed_hamilton": {
          "words": 98980,
          "shared_rare_4grams": 202,
          "docs": 47,
          "shared_per_10k_words": 20.408
        },
        "impostor_dickens": {
          "words": 358000,
          "shared_rare_4grams": 709,
          "docs": 1,
          "shared_per_10k_words": 19.804
        },
        "impostor_hawthorne": {
          "words": 232000,
          "shared_rare_4grams": 456,
          "docs": 2,
          "shared_per_10k_words": 19.655
        },
        "bleak_house_esther": {
          "words": 202000,
          "shared_rare_4grams": 397,
          "docs": 1,
          "shared_per_10k_words": 19.653
        },
        "fed_jay": {
          "words": 5352,
          "shared_rare_4grams": 10,
          "docs": 3,
          "shared_per_10k_words": 18.685
        },
        "impostor_melville": {
          "words": 215667,
          "shared_rare_4grams": 321,
          "docs": 1,
          "shared_per_10k_words": 14.884
        },
        "bleak_house_omniscient": {
          "words": 152000,
          "shared_rare_4grams": 207,
          "docs": 1,
          "shared_per_10k_words": 13.618
        },
        "fed_joint": {
          "words": 5552,
          "shared_rare_4grams": 6,
          "docs": 3,
          "shared_per_10k_words": 10.807
        },
        "impostor_longfellow": {
          "words": 42000,
          "shared_rare_4grams": 35,
          "docs": 1,
          "shared_per_10k_words": 8.333
        }
      },
      "top_25_docs": [
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_malachi",
          "author_class": "kjv_1769",
          "words": 1784,
          "shared_rare_4grams": 611,
          "shared_per_10k_words": 3424.888
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "author_class": "kjv_1769",
          "words": 36000,
          "shared_rare_4grams": 8768,
          "shared_per_10k_words": 2435.556
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "author_class": "kjv_1769",
          "words": 23727,
          "shared_rare_4grams": 1905,
          "shared_per_10k_words": 802.883
        },
        {
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "author_class": "pratt",
          "words": 56000,
          "shared_rare_4grams": 4278,
          "shared_per_10k_words": 763.929
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_micah",
          "author_class": "kjv_1769",
          "words": 2000,
          "shared_rare_4grams": 119,
          "shared_per_10k_words": 595.0
        },
        {
          "doc_id": "joseph_smith_dictated__pooled",
          "author_class": "joseph_smith_dictated",
          "words": 102000,
          "shared_rare_4grams": 4142,
          "shared_per_10k_words": 406.078
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_luke",
          "author_class": "kjv_1769",
          "words": 25986,
          "shared_rare_4grams": 876,
          "shared_per_10k_words": 337.105
        },
        {
          "doc_id": "phelps__pooled",
          "author_class": "phelps",
          "words": 3613,
          "shared_rare_4grams": 119,
          "shared_per_10k_words": 329.366
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "author_class": "kjv_1769",
          "words": 18000,
          "shared_rare_4grams": 548,
          "shared_per_10k_words": 304.444
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_mark",
          "author_class": "kjv_1769",
          "words": 14000,
          "shared_rare_4grams": 405,
          "shared_per_10k_words": 289.286
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "author_class": "kjv_1769",
          "words": 24000,
          "shared_rare_4grams": 635,
          "shared_per_10k_words": 264.583
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_joel",
          "author_class": "kjv_1769",
          "words": 2000,
          "shared_rare_4grams": 51,
          "shared_per_10k_words": 255.0
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_zechariah",
          "author_class": "kjv_1769",
          "words": 6000,
          "shared_rare_4grams": 144,
          "shared_per_10k_words": 240.0
        },
        {
          "doc_id": "cowdery__pooled",
          "author_class": "cowdery",
          "words": 20000,
          "shared_rare_4grams": 477,
          "shared_per_10k_words": 238.5
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_revelation",
          "author_class": "kjv_1769",
          "words": 12000,
          "shared_rare_4grams": 281,
          "shared_per_10k_words": 234.167
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "author_class": "kjv_1769",
          "words": 28000,
          "shared_rare_4grams": 627,
          "shared_per_10k_words": 223.929
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_peter",
          "author_class": "kjv_1769",
          "words": 1555,
          "shared_rare_4grams": 34,
          "shared_per_10k_words": 218.65
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "author_class": "kjv_1769",
          "words": 42000,
          "shared_rare_4grams": 911,
          "shared_per_10k_words": 216.905
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_1_john",
          "author_class": "kjv_1769",
          "words": 2000,
          "shared_rare_4grams": 43,
          "shared_per_10k_words": 215.0
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "author_class": "kjv_1769",
          "words": 32000,
          "shared_rare_4grams": 652,
          "shared_per_10k_words": 203.75
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_colossians",
          "author_class": "kjv_1769",
          "words": 1981,
          "shared_rare_4grams": 39,
          "shared_per_10k_words": 196.87
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_hosea",
          "author_class": "kjv_1769",
          "words": 4000,
          "shared_rare_4grams": 77,
          "shared_per_10k_words": 192.5
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_1_corinthians",
          "author_class": "kjv_1769",
          "words": 8000,
          "shared_rare_4grams": 150,
          "shared_per_10k_words": 187.5
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_zephaniah",
          "author_class": "kjv_1769",
          "words": 1621,
          "shared_rare_4grams": 30,
          "shared_per_10k_words": 185.071
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_amos",
          "author_class": "kjv_1769",
          "words": 4000,
          "shared_rare_4grams": 73,
          "shared_per_10k_words": 182.5
        }
      ]
    },
    "pca_2d": {
      "explained_variance_ratio": [
        0.1103,
        0.0604
      ],
      "points": [
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0000",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.091,
          "pc2": 4.292
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0001",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.974,
          "pc2": 2.8
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0003",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.272,
          "pc2": 5.232
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0005",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.243,
          "pc2": 5.181
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0007",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.941,
          "pc2": 1.323
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0009",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.858,
          "pc2": 1.288
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0011",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.59,
          "pc2": -3.295
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0013",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.84,
          "pc2": -3.944
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0015",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.856,
          "pc2": 0.787
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0017",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.115,
          "pc2": -2.714
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0019",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.521,
          "pc2": -0.194
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0021",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.068,
          "pc2": -1.164
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0023",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.486,
          "pc2": -1.928
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0025",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.017,
          "pc2": -3.893
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0026",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.598,
          "pc2": -2.203
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0028",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.334,
          "pc2": -2.386
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0030",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.667,
          "pc2": -0.686
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0032",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.583,
          "pc2": 2.502
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0034",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.7,
          "pc2": 3.895
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0036",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.402,
          "pc2": -4.652
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0038",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.336,
          "pc2": 1.523
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0040",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.14,
          "pc2": 2.568
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0042",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.211,
          "pc2": -0.152
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0044",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.952,
          "pc2": 7.687
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0046",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.756,
          "pc2": 9.11
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0048",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.641,
          "pc2": 3.884
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0050",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.376,
          "pc2": 6.453
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0052",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.53,
          "pc2": 1.382
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0053",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.877,
          "pc2": -3.794
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0055",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.554,
          "pc2": 0.586
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0057",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.959,
          "pc2": -2.2
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0059",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.604,
          "pc2": 5.047
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0061",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.774,
          "pc2": 6.311
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0063",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.372,
          "pc2": 3.45
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0065",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.487,
          "pc2": 8.084
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0067",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.312,
          "pc2": -0.286
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0069",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.444,
          "pc2": 0.711
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0071",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.934,
          "pc2": -5.335
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0073",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.833,
          "pc2": 0.584
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0075",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.94,
          "pc2": -3.909
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0077",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.784,
          "pc2": 2.15
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0079",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.297,
          "pc2": 5.071
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0080",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.738,
          "pc2": 6.513
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0082",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 2.906,
          "pc2": 9.578
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0084",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.352,
          "pc2": 9.949
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0086",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.452,
          "pc2": 1.48
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0088",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.487,
          "pc2": 8.821
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0090",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.094,
          "pc2": -1.958
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0092",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.852,
          "pc2": 9.54
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0094",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.921,
          "pc2": 8.41
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0096",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.343,
          "pc2": 8.007
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0098",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.785,
          "pc2": 0.681
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0100",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.457,
          "pc2": 1.057
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0102",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.108,
          "pc2": 0.381
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0104",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.192,
          "pc2": 5.765
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0106",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.9,
          "pc2": 8.705
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0107",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.79,
          "pc2": 6.357
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0109",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.485,
          "pc2": -7.43
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0111",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.95,
          "pc2": -0.607
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0113",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.755,
          "pc2": -1.364
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0115",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.611,
          "pc2": -0.627
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0117",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.36,
          "pc2": 3.149
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0119",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.672,
          "pc2": 5.835
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0121",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.2,
          "pc2": -1.138
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0123",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.765,
          "pc2": 2.645
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0125",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.954,
          "pc2": 0.933
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0127",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.524,
          "pc2": 6.977
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0129",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.903,
          "pc2": -0.549
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0131",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.068,
          "pc2": 5.045
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0133",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.931,
          "pc2": -3.652
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.899,
          "pc2": 0.286
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.194,
          "pc2": -1.85
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.333,
          "pc2": 0.779
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -0.68,
          "pc2": 1.472
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_leviticus__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_leviticus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.968,
          "pc2": 1.229
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0001",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.828,
          "pc2": 3.69
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0010",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.063,
          "pc2": 0.094
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_deuteronomy__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.819,
          "pc2": -0.437
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_joshua__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_joshua",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.617,
          "pc2": 0.481
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_judges__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_judges",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.016,
          "pc2": 5.069
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.46,
          "pc2": -1.068
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0010",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.324,
          "pc2": -0.291
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_samuel__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.623,
          "pc2": 0.472
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_kings__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.98,
          "pc2": 1.927
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_kings__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.013,
          "pc2": 2.22
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_chronicles__c0002",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.125,
          "pc2": 6.004
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0002",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.377,
          "pc2": 3.005
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0011",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.512,
          "pc2": 4.36
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_esther__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_esther",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.256,
          "pc2": 4.402
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_job__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_job",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.221,
          "pc2": -4.171
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.716,
          "pc2": -5.178
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0017",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.649,
          "pc2": -6.775
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_proverbs__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_proverbs",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -1.813,
          "pc2": -4.056
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.06,
          "pc2": -0.28
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0014",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.236,
          "pc2": -3.646
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.954,
          "pc2": -2.436
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0015",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.938,
          "pc2": 2.553
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 7.093,
          "pc2": -2.845
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0012",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.787,
          "pc2": -0.946
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_daniel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_daniel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.104,
          "pc2": 2.231
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_zechariah__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_zechariah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.121,
          "pc2": -1.969
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_matthew__c0005",
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.724,
          "pc2": 1.252
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_mark__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_mark",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.794,
          "pc2": -0.259
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_luke__c0006",
          "doc_id": "kjv_1769__kjv__1611__new_testament_luke",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.307,
          "pc2": -4.893
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_john__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.579,
          "pc2": -5.315
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_acts__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.176,
          "pc2": 2.006
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_romans__c0001",
          "doc_id": "kjv_1769__kjv__1611__new_testament_romans",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.313,
          "pc2": -4.775
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_2_corinthians__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_corinthians",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.889,
          "pc2": -7.166
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_hebrews__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_hebrews",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.585,
          "pc2": -1.225
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_revelation__c0005",
          "doc_id": "kjv_1769__kjv__1611__new_testament_revelation",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.792,
          "pc2": 0.038
        },
        {
          "chunk_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815__c0000",
          "doc_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1815,
          "pc1": -0.076,
          "pc2": 2.941
        },
        {
          "chunk_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811__c0001",
          "doc_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1811,
          "pc1": 1.109,
          "pc2": 1.806
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0000",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.422,
          "pc2": 6.046
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0006",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.482,
          "pc2": 6.143
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0013",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.201,
          "pc2": 5.414
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0019",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.487,
          "pc2": 5.156
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle__c0000",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -0.973,
          "pc2": 3.959
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle__c0002",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -1.306,
          "pc2": 1.86
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0005",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.994,
          "pc2": 0.164
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0011",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.009,
          "pc2": 1.7
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0018",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.994,
          "pc2": 1.679
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0025",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.621,
          "pc2": -0.291
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0031",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.811,
          "pc2": -1.164
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0038",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.994,
          "pc2": 0.834
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0002",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": -0.694,
          "pc2": 3.101
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0009",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": 0.235,
          "pc2": -1.481
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775__c0005",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1775,
          "pc1": -1.64,
          "pc2": 0.205
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0005",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -0.886,
          "pc2": 4.743
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0011",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.561,
          "pc2": 5.021
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0018",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.702,
          "pc2": 6.56
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0000",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -4.836,
          "pc2": -3.222
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0007",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 0.059,
          "pc2": 0.161
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0014",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.231,
          "pc2": 0.369
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0020",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.833,
          "pc2": 1.442
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0027",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.599,
          "pc2": -3.707
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0033",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.518,
          "pc2": -0.424
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0040",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.359,
          "pc2": 4.802
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0046",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.15,
          "pc2": -1.556
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0053",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 1.773,
          "pc2": -4.808
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0005",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.35,
          "pc2": -2.855
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0012",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.361,
          "pc2": -3.044
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0018",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.142,
          "pc2": -3.629
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0025",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.701,
          "pc2": -4.303
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0032",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.021,
          "pc2": -3.433
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0038",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.492,
          "pc2": -1.352
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0045",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.869,
          "pc2": -4.012
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0051",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.816,
          "pc2": -5.591
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0058",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.58,
          "pc2": -3.385
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0064",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.227,
          "pc2": -3.776
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0071",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.772,
          "pc2": -3.968
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0077",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -2.075,
          "pc2": -2.471
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0084",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -2.416,
          "pc2": -3.551
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0002",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 3.328,
          "pc2": 2.599
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0009",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 2.167,
          "pc2": 3.344
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0016",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": -3.305,
          "pc2": 3.308
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0000",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -2.321,
          "pc2": -2.956
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0001",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.475,
          "pc2": -6.721
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0002",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.522,
          "pc2": -8.538
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0000",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 0.329,
          "pc2": 0.348
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0002",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -3.035,
          "pc2": -0.169
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0004",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -3.489,
          "pc2": -4.104
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0006",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -2.291,
          "pc2": -2.847
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0008",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -1.28,
          "pc2": -5.115
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0010",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.349,
          "pc2": -6.111
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0012",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 7.974,
          "pc2": -5.564
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0014",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.821,
          "pc2": -7.293
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0016",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 2.616,
          "pc2": -3.834
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0018",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.56,
          "pc2": -6.434
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0020",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.574,
          "pc2": -7.353
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0022",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.661,
          "pc2": -6.946
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0025",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.763,
          "pc2": -7.963
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0027",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.373,
          "pc2": -5.323
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0029",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.577,
          "pc2": -5.357
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0031",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.408,
          "pc2": -4.515
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0033",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.998,
          "pc2": -3.58
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0035",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -0.387,
          "pc2": -2.586
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0037",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.608,
          "pc2": -4.912
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0039",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 3.729,
          "pc2": -4.164
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0041",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 2.611,
          "pc2": -4.43
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0043",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.647,
          "pc2": -5.576
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0045",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.349,
          "pc2": -3.725
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0047",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.257,
          "pc2": -5.214
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0050",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -1.302,
          "pc2": 1.546
        },
        {
          "chunk_id": "rigdon_early__pooled__c0000",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1838,
          "pc1": -4.668,
          "pc2": -0.499
        },
        {
          "chunk_id": "rigdon_early__pooled__c0001",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1838,
          "pc1": -4.851,
          "pc2": -2.129
        },
        {
          "chunk_id": "rigdon_early__pooled__c0002",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1838,
          "pc1": -0.823,
          "pc2": -3.334
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0000",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.361,
          "pc2": 4.22
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0001",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.006,
          "pc2": 4.578
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0002",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.495,
          "pc2": 3.665
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0003",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.009,
          "pc2": 1.313
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0004",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.627,
          "pc2": -0.184
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0005",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.792,
          "pc2": 0.937
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0006",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.298,
          "pc2": 1.393
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0007",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.39,
          "pc2": 2.47
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0008",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.444,
          "pc2": -0.225
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0009",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.007,
          "pc2": 3.966
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0010",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.847,
          "pc2": 1.685
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0011",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.185,
          "pc2": 2.851
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0012",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.279,
          "pc2": 3.649
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0013",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.269,
          "pc2": -0.636
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0014",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.187,
          "pc2": 2.425
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0015",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.369,
          "pc2": -0.465
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0016",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.559,
          "pc2": 0.128
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0017",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.934,
          "pc2": 1.126
        },
        {
          "chunk_id": "cowdery__pooled__c0000",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.167,
          "pc2": -2.638
        },
        {
          "chunk_id": "cowdery__pooled__c0001",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.983,
          "pc2": -0.602
        },
        {
          "chunk_id": "cowdery__pooled__c0002",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.972,
          "pc2": -1.82
        },
        {
          "chunk_id": "cowdery__pooled__c0003",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.602,
          "pc2": -1.46
        },
        {
          "chunk_id": "cowdery__pooled__c0004",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -1.126,
          "pc2": 0.014
        },
        {
          "chunk_id": "cowdery__pooled__c0005",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 2.223,
          "pc2": 0.24
        },
        {
          "chunk_id": "cowdery__pooled__c0006",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -0.57,
          "pc2": -0.641
        },
        {
          "chunk_id": "cowdery__pooled__c0007",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -5.382,
          "pc2": 0.802
        },
        {
          "chunk_id": "cowdery__pooled__c0008",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -5.224,
          "pc2": -0.624
        },
        {
          "chunk_id": "cowdery__pooled__c0009",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 0.726,
          "pc2": -2.953
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0000",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -4.206,
          "pc2": -0.198
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0005",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -3.806,
          "pc2": -0.823
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0011",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -5.533,
          "pc2": -1.967
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0017",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -4.063,
          "pc2": -1.561
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0003",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.023,
          "pc2": 1.475
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0008",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -0.764,
          "pc2": -0.406
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0014",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.462,
          "pc2": -0.796
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0020",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.638,
          "pc2": -0.601
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0026",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": 2.058,
          "pc2": -5.967
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0003",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.299,
          "pc2": 1.071
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0009",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": 1.457,
          "pc2": -4.303
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0015",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -2.855,
          "pc2": 2.353
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0021",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.015,
          "pc2": 1.624
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0026",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.851,
          "pc2": 0.617
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0032",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.131,
          "pc2": 1.084
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0038",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.402,
          "pc2": 0.001
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0044",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -6.014,
          "pc2": 1.511
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0049",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.532,
          "pc2": 1.554
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0055",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.308,
          "pc2": 0.806
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0061",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.827,
          "pc2": 2.667
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0067",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -6.633,
          "pc2": -0.533
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0072",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.165,
          "pc2": 0.242
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0078",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.606,
          "pc2": -1.709
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0005",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -4.7,
          "pc2": -1.929
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0011",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -2.82,
          "pc2": -1.456
        },
        {
          "chunk_id": "phelps__pooled__c0000",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -3.161,
          "pc2": -2.481
        },
        {
          "chunk_id": "phelps__pooled__c0001",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": 0.084,
          "pc2": -3.733
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0000",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.337,
          "pc2": 1.265
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0001",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.687,
          "pc2": 2.603
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0002",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.322,
          "pc2": 1.389
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0004",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -6.801,
          "pc2": -0.291
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0005",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.608,
          "pc2": -1.122
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0006",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.876,
          "pc2": 1.954
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0008",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -1.338,
          "pc2": 0.021
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0009",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.239,
          "pc2": -0.077
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0010",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.664,
          "pc2": -0.582
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0012",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.667,
          "pc2": 2.227
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0013",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.09,
          "pc2": 0.741
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0015",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.069,
          "pc2": 1.939
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0016",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.391,
          "pc2": 4.572
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0017",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.217,
          "pc2": 2.841
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0019",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.225,
          "pc2": 1.139
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0020",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -0.134,
          "pc2": -0.296
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0021",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": 0.163,
          "pc2": 0.52
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0023",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.081,
          "pc2": -0.795
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0024",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.813,
          "pc2": 0.73
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0026",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.788,
          "pc2": -0.167
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0000",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -7.285,
          "pc2": 0.367
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0015",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.468,
          "pc2": 1.047
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0030",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.103,
          "pc2": -1.883
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0045",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -6.034,
          "pc2": 1.317
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0060",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.111,
          "pc2": -4.972
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0076",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -6.322,
          "pc2": 0.285
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0004",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.549,
          "pc2": 1.519
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0019",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -5.893,
          "pc2": 0.807
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0034",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -5.078,
          "pc2": -0.23
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0050",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.243,
          "pc2": 2.178
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0065",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -4.756,
          "pc2": 1.414
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0006",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -6.927,
          "pc2": 0.9
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0021",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.575,
          "pc2": -2.086
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0037",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.156,
          "pc2": 0.273
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0052",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.79,
          "pc2": -0.922
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0067",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.253,
          "pc2": -1.027
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0082",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.413,
          "pc2": -1.679
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0098",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.986,
          "pc2": -1.018
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0113",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.354,
          "pc2": -2.981
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0128",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.17,
          "pc2": -3.564
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0143",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.093,
          "pc2": -3.176
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0159",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.046,
          "pc2": -3.848
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0174",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.845,
          "pc2": -1.828
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0010",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -4.436,
          "pc2": -3.882
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0025",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -5.147,
          "pc2": -3.348
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0004",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.469,
          "pc2": -0.089
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0019",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.526,
          "pc2": -1.715
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0034",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.026,
          "pc2": -0.163
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0049",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.395,
          "pc2": 0.258
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0065",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -4.43,
          "pc2": -1.345
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0006",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -6.569,
          "pc2": -0.433
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0021",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -3.88,
          "pc2": -3.455
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0036",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -5.942,
          "pc2": -1.166
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0010",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -4.918,
          "pc2": 1.253
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0025",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -5.714,
          "pc2": 0.999
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0040",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -6.427,
          "pc2": 0.977
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0055",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -7.004,
          "pc2": 3.036
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0010",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -4.189,
          "pc2": -0.626
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0025",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.051,
          "pc2": 0.434
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0040",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.591,
          "pc2": 1.133
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0055",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.035,
          "pc2": 1.504
        },
        {
          "chunk_id": "impostor__longfellow__1849__kavanagh__c0006",
          "doc_id": "impostor__longfellow__1849__kavanagh",
          "plot_group": "impostors_19c",
          "author_class": "impostor_longfellow",
          "year": 1849,
          "pc1": -6.508,
          "pc2": 1.226
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0000",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -3.596,
          "pc2": 0.819
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0015",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.904,
          "pc2": -2.898
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0030",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -6.083,
          "pc2": -0.399
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0046",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -7.517,
          "pc2": -1.486
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0061",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.92,
          "pc2": -0.724
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0076",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.649,
          "pc2": -0.13
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0091",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.047,
          "pc2": 0.459
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0107",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.217,
          "pc2": -1.094
        }
      ]
    }
  },
  "controlled": {
    "cosine_delta_without_pb": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7514,
        "phelps": 0.9411,
        "cowdery": 1.0014,
        "joseph_smith_holograph": 1.0186,
        "ethan_smith": 1.0624,
        "rigdon_early": 1.0744,
        "spalding": 1.1102,
        "pratt": 1.2307
      },
      "cutoff": 1.2598,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.8167,
        "phelps": 0.1333,
        "ethan_smith": 0.0333,
        "spalding": 0.0083,
        "cowdery": 0.0083
      }
    },
    "cosine_delta_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7804,
        "kjv_1769": 0.8534,
        "phelps": 0.9457,
        "pseudo_biblical": 0.9869,
        "cowdery": 1.0345,
        "joseph_smith_holograph": 1.0389,
        "rigdon_early": 1.0889,
        "ethan_smith": 1.097,
        "spalding": 1.137,
        "pratt": 1.2319
      },
      "cutoff": 1.0745,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.5417,
        "phelps": 0.2417,
        "kjv_1769": 0.1667,
        "pseudo_biblical": 0.05
      }
    },
    "cosine_delta_char4_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7687,
        "kjv_1769": 0.7935,
        "pseudo_biblical": 0.9283,
        "cowdery": 1.0107,
        "phelps": 1.0135,
        "joseph_smith_holograph": 1.0547,
        "ethan_smith": 1.0746,
        "rigdon_early": 1.0869,
        "spalding": 1.169,
        "pratt": 1.2934
      },
      "cutoff": 1.1214
    },
    "general_impostors_without_pb": {
      "cowdery": {
        "mean": 0.4209,
        "median": 0.4125,
        "p90": 0.64,
        "frac_ge_0_6": 0.15,
        "scores": [
          0.35,
          0.287,
          0.463,
          0.487,
          0.625,
          0.675,
          0.688,
          0.425,
          0.325,
          0.537,
          0.275,
          0.5,
          0.188,
          0.525,
          0.375,
          0.487,
          0.4,
          0.487,
          0.312,
          0.275,
          0.425,
          0.525,
          0.662,
          0.438,
          0.375,
          0.275,
          0.263,
          0.375,
          0.375,
          0.375,
          0.487,
          0.212,
          0.362,
          0.275,
          0.637,
          0.338,
          0.688,
          0.188,
          0.45,
          0.425
        ]
      },
      "ethan_smith": {
        "mean": 0.3803,
        "median": 0.375,
        "p90": 0.5663,
        "frac_ge_0_6": 0.1,
        "scores": [
          0.188,
          0.188,
          0.35,
          0.212,
          0.375,
          0.65,
          0.375,
          0.55,
          0.325,
          0.487,
          0.287,
          0.6,
          0.438,
          0.4,
          0.388,
          0.425,
          0.35,
          0.5,
          0.312,
          0.537,
          0.3,
          0.4,
          0.375,
          0.562,
          0.6,
          0.388,
          0.138,
          0.375,
          0.3,
          0.138,
          0.613,
          0.362,
          0.4,
          0.163,
          0.45,
          0.35,
          0.537,
          0.275,
          0.212,
          0.338
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.75,
        "median": 0.7875,
        "p90": 0.9387,
        "frac_ge_0_6": 0.825,
        "scores": [
          0.637,
          0.762,
          0.85,
          0.688,
          0.95,
          0.975,
          0.95,
          0.887,
          0.662,
          0.762,
          0.8,
          0.838,
          0.5,
          0.812,
          0.362,
          0.938,
          0.812,
          0.762,
          0.713,
          0.713,
          0.887,
          0.912,
          0.812,
          0.887,
          0.6,
          0.688,
          0.438,
          0.375,
          0.662,
          0.775,
          0.887,
          0.425,
          0.762,
          0.812,
          0.938,
          0.5,
          0.975,
          0.537,
          0.825,
          0.925
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.3553,
        "median": 0.2937,
        "p90": 0.7538,
        "frac_ge_0_6": 0.2,
        "scores": [
          0.188,
          0.188,
          0.287,
          0.113,
          0.525,
          0.8,
          0.688,
          0.875,
          0.4,
          0.3,
          0.388,
          0.6,
          0.025,
          0.3,
          0.013,
          0.825,
          0.163,
          0.225,
          0.013,
          0.388,
          0.388,
          0.75,
          0.45,
          0.188,
          0.025,
          0.263,
          0.175,
          0.037,
          0.188,
          0.425,
          0.787,
          0.013,
          0.163,
          0.588,
          0.562,
          0.212,
          0.55,
          0.163,
          0.237,
          0.75
        ]
      },
      "phelps": {
        "mean": 0.5497,
        "median": 0.5688,
        "p90": 0.8262,
        "frac_ge_0_6": 0.475,
        "scores": [
          0.375,
          0.4,
          0.613,
          0.287,
          0.588,
          0.938,
          0.825,
          0.875,
          0.6,
          0.6,
          0.388,
          0.838,
          0.375,
          0.45,
          0.125,
          0.7,
          0.463,
          0.55,
          0.25,
          0.4,
          0.8,
          0.688,
          0.688,
          0.6,
          0.525,
          0.65,
          0.475,
          0.362,
          0.65,
          0.412,
          0.775,
          0.287,
          0.625,
          0.237,
          0.75,
          0.438,
          0.775,
          0.175,
          0.55,
          0.887
        ]
      },
      "pratt": {
        "mean": 0.2781,
        "median": 0.2875,
        "p90": 0.375,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.212,
          0.325,
          0.388,
          0.263,
          0.3,
          0.375,
          0.287,
          0.338,
          0.163,
          0.325,
          0.263,
          0.3,
          0.212,
          0.275,
          0.275,
          0.275,
          0.175,
          0.287,
          0.125,
          0.325,
          0.287,
          0.375,
          0.188,
          0.35,
          0.325,
          0.362,
          0.2,
          0.275,
          0.263,
          0.15,
          0.338,
          0.15,
          0.35,
          0.113,
          0.338,
          0.212,
          0.425,
          0.225,
          0.338,
          0.375
        ]
      },
      "rigdon_early": {
        "mean": 0.2922,
        "median": 0.2688,
        "p90": 0.47,
        "frac_ge_0_6": 0.025,
        "scores": [
          0.163,
          0.087,
          0.438,
          0.325,
          0.325,
          0.537,
          0.463,
          0.463,
          0.212,
          0.425,
          0.25,
          0.25,
          0.163,
          0.3,
          0.225,
          0.463,
          0.312,
          0.15,
          0.013,
          0.65,
          0.25,
          0.325,
          0.412,
          0.237,
          0.1,
          0.275,
          0.537,
          0.087,
          0.188,
          0.263,
          0.388,
          0.125,
          0.212,
          0.075,
          0.412,
          0.263,
          0.438,
          0.025,
          0.3,
          0.562
        ]
      },
      "spalding": {
        "mean": 0.1847,
        "median": 0.1688,
        "p90": 0.3275,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.163,
          0.163,
          0.062,
          0.113,
          0.125,
          0.225,
          0.1,
          0.175,
          0.0,
          0.362,
          0.237,
          0.25,
          0.45,
          0.163,
          0.225,
          0.125,
          0.2,
          0.263,
          0.275,
          0.45,
          0.05,
          0.1,
          0.138,
          0.263,
          0.325,
          0.35,
          0.188,
          0.225,
          0.1,
          0.025,
          0.163,
          0.3,
          0.175,
          0.025,
          0.113,
          0.15,
          0.2,
          0.3,
          0.037,
          0.037
        ]
      }
    },
    "general_impostors_with_pb_and_kjv": {
      "cowdery": {
        "mean": 0.1878,
        "median": 0.2,
        "p90": 0.2888,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.175,
          0.163,
          0.212,
          0.2,
          0.25,
          0.3,
          0.3,
          0.287,
          0.275,
          0.263,
          0.2,
          0.175,
          0.037,
          0.225,
          0.15,
          0.138,
          0.225,
          0.212,
          0.225,
          0.138,
          0.212,
          0.1,
          0.388,
          0.237,
          0.15,
          0.125,
          0.075,
          0.113,
          0.275,
          0.125,
          0.225,
          0.125,
          0.075,
          0.075,
          0.2,
          0.113,
          0.312,
          0.087,
          0.2,
          0.15
        ]
      },
      "ethan_smith": {
        "mean": 0.1056,
        "median": 0.0875,
        "p90": 0.1875,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.025,
          0.087,
          0.087,
          0.05,
          0.075,
          0.163,
          0.087,
          0.087,
          0.15,
          0.15,
          0.05,
          0.188,
          0.125,
          0.1,
          0.15,
          0.138,
          0.087,
          0.188,
          0.05,
          0.212,
          0.075,
          0.062,
          0.125,
          0.125,
          0.2,
          0.1,
          0.062,
          0.1,
          0.037,
          0.062,
          0.2,
          0.188,
          0.125,
          0.037,
          0.075,
          0.125,
          0.037,
          0.075,
          0.075,
          0.087
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.5256,
        "median": 0.5563,
        "p90": 0.715,
        "frac_ge_0_6": 0.475,
        "scores": [
          0.425,
          0.475,
          0.637,
          0.362,
          0.812,
          0.75,
          0.762,
          0.713,
          0.6,
          0.562,
          0.6,
          0.537,
          0.188,
          0.613,
          0.188,
          0.738,
          0.613,
          0.438,
          0.45,
          0.463,
          0.675,
          0.625,
          0.625,
          0.512,
          0.325,
          0.525,
          0.212,
          0.212,
          0.525,
          0.487,
          0.688,
          0.2,
          0.6,
          0.55,
          0.675,
          0.412,
          0.7,
          0.212,
          0.625,
          0.713
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.1259,
        "median": 0.0812,
        "p90": 0.305,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.05,
          0.113,
          0.025,
          0.025,
          0.113,
          0.3,
          0.225,
          0.412,
          0.237,
          0.062,
          0.1,
          0.113,
          0.013,
          0.037,
          0.0,
          0.45,
          0.062,
          0.087,
          0.025,
          0.075,
          0.125,
          0.188,
          0.35,
          0.0,
          0.013,
          0.062,
          0.113,
          0.0,
          0.037,
          0.2,
          0.3,
          0.013,
          0.05,
          0.188,
          0.125,
          0.025,
          0.15,
          0.037,
          0.037,
          0.5
        ]
      },
      "phelps": {
        "mean": 0.2881,
        "median": 0.3,
        "p90": 0.5262,
        "frac_ge_0_6": 0.025,
        "scores": [
          0.1,
          0.138,
          0.188,
          0.075,
          0.45,
          0.525,
          0.375,
          0.55,
          0.45,
          0.312,
          0.2,
          0.588,
          0.263,
          0.062,
          0.013,
          0.325,
          0.138,
          0.325,
          0.188,
          0.287,
          0.312,
          0.362,
          0.362,
          0.325,
          0.3,
          0.35,
          0.325,
          0.25,
          0.537,
          0.125,
          0.463,
          0.062,
          0.3,
          0.15,
          0.225,
          0.325,
          0.237,
          0.025,
          0.212,
          0.725
        ]
      },
      "pratt": {
        "mean": 0.1,
        "median": 0.1,
        "p90": 0.15,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.025,
          0.1,
          0.113,
          0.138,
          0.075,
          0.1,
          0.163,
          0.1,
          0.15,
          0.113,
          0.113,
          0.062,
          0.075,
          0.1,
          0.037,
          0.1,
          0.05,
          0.113,
          0.087,
          0.175,
          0.087,
          0.087,
          0.138,
          0.087,
          0.113,
          0.1,
          0.15,
          0.05,
          0.138,
          0.062,
          0.1,
          0.075,
          0.075,
          0.087,
          0.1,
          0.075,
          0.212,
          0.062,
          0.087,
          0.125
        ]
      },
      "pseudo_biblical": {
        "mean": 0.2631,
        "median": 0.2688,
        "p90": 0.315,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.275,
          0.237,
          0.237,
          0.263,
          0.338,
          0.163,
          0.3,
          0.388,
          0.2,
          0.275,
          0.312,
          0.312,
          0.312,
          0.312,
          0.175,
          0.312,
          0.275,
          0.3,
          0.163,
          0.312,
          0.312,
          0.275,
          0.263,
          0.212,
          0.2,
          0.237,
          0.212,
          0.15,
          0.275,
          0.312,
          0.263,
          0.263,
          0.237,
          0.312,
          0.375,
          0.237,
          0.375,
          0.2,
          0.188,
          0.163
        ]
      },
      "rigdon_early": {
        "mean": 0.1091,
        "median": 0.1,
        "p90": 0.2175,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.062,
          0.037,
          0.113,
          0.037,
          0.113,
          0.263,
          0.275,
          0.2,
          0.037,
          0.125,
          0.075,
          0.113,
          0.013,
          0.062,
          0.113,
          0.113,
          0.125,
          0.05,
          0.0,
          0.263,
          0.113,
          0.05,
          0.212,
          0.013,
          0.025,
          0.062,
          0.425,
          0.0,
          0.05,
          0.1,
          0.15,
          0.05,
          0.1,
          0.15,
          0.175,
          0.1,
          0.188,
          0.0,
          0.025,
          0.188
        ]
      },
      "spalding": {
        "mean": 0.0347,
        "median": 0.0188,
        "p90": 0.0888,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.05,
          0.013,
          0.0,
          0.025,
          0.037,
          0.013,
          0.013,
          0.062,
          0.0,
          0.025,
          0.013,
          0.013,
          0.087,
          0.0,
          0.025,
          0.025,
          0.087,
          0.013,
          0.0,
          0.075,
          0.013,
          0.062,
          0.037,
          0.025,
          0.188,
          0.1,
          0.1,
          0.037,
          0.013,
          0.013,
          0.013,
          0.125,
          0.025,
          0.0,
          0.0,
          0.0,
          0.013,
          0.037,
          0.013,
          0.0
        ]
      },
      "kjv_1769": {
        "mean": 0.4822,
        "median": 0.4875,
        "p90": 0.7,
        "frac_ge_0_6": 0.225,
        "scores": [
          0.588,
          0.338,
          0.613,
          0.325,
          0.7,
          0.688,
          0.613,
          0.588,
          0.325,
          0.5,
          0.562,
          0.775,
          0.4,
          0.487,
          0.15,
          0.35,
          0.487,
          0.45,
          0.588,
          0.287,
          0.6,
          0.5,
          0.3,
          0.475,
          0.25,
          0.438,
          0.338,
          0.35,
          0.338,
          0.487,
          0.7,
          0.225,
          0.438,
          0.512,
          0.575,
          0.4,
          0.775,
          0.475,
          0.725,
          0.575
        ]
      }
    },
    "bayesian_prior_sensitivity": [
      {
        "prior_unknown": 0.05,
        "mean_posterior": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2438,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.2201,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5361
        },
        "assigned_chapter_share": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2417,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.225,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5333
        }
      },
      {
        "prior_unknown": 0.1,
        "mean_posterior": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2414,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.2167,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5419
        },
        "assigned_chapter_share": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2417,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.225,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5333
        }
      },
      {
        "prior_unknown": 0.25,
        "mean_posterior": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2381,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.2106,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5513
        },
        "assigned_chapter_share": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2333,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.2083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5583
        }
      },
      {
        "prior_unknown": 0.5,
        "mean_posterior": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2356,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.2042,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5602
        },
        "assigned_chapter_share": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2333,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.2083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5583
        }
      },
      {
        "prior_unknown": 0.75,
        "mean_posterior": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2342,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1984,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5674
        },
        "assigned_chapter_share": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2333,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1917,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.575
        }
      },
      {
        "prior_unknown": 0.9,
        "mean_posterior": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2333,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1944,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.5723
        },
        "assigned_chapter_share": {
          "cowdery": 0.0,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.2333,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.1917,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.575
        }
      }
    ],
    "rare_4gram_reuse": {
      "bom_rare_4gram_types": 28771,
      "by_class": {
        "joseph_smith_dictated": {
          "words": 102000,
          "shared_rare_4grams": 3798,
          "docs": 1,
          "shared_per_10k_words": 372.353
        },
        "phelps": {
          "words": 3613,
          "shared_rare_4grams": 109,
          "docs": 1,
          "shared_per_10k_words": 301.688
        },
        "pratt": {
          "words": 277958,
          "shared_rare_4grams": 5000,
          "docs": 4,
          "shared_per_10k_words": 179.883
        },
        "cowdery": {
          "words": 20000,
          "shared_rare_4grams": 327,
          "docs": 1,
          "shared_per_10k_words": 163.5
        },
        "kjv_1769": {
          "words": 748829,
          "shared_rare_4grams": 11309,
          "docs": 55,
          "shared_per_10k_words": 151.022
        },
        "joseph_smith_holograph": {
          "words": 6000,
          "shared_rare_4grams": 63,
          "docs": 1,
          "shared_per_10k_words": 105.0
        },
        "pseudo_biblical": {
          "words": 575742,
          "shared_rare_4grams": 5511,
          "docs": 14,
          "shared_per_10k_words": 95.72
        },
        "rigdon_early": {
          "words": 5531,
          "shared_rare_4grams": 52,
          "docs": 1,
          "shared_per_10k_words": 94.016
        },
        "ethan_smith": {
          "words": 53579,
          "shared_rare_4grams": 276,
          "docs": 1,
          "shared_per_10k_words": 51.513
        },
        "spalding": {
          "words": 36000,
          "shared_rare_4grams": 150,
          "docs": 1,
          "shared_per_10k_words": 41.667
        },
        "fed_madison": {
          "words": 29463,
          "shared_rare_4grams": 72,
          "docs": 14,
          "shared_per_10k_words": 24.437
        },
        "impostor_irving": {
          "words": 251711,
          "shared_rare_4grams": 564,
          "docs": 2,
          "shared_per_10k_words": 22.407
        },
        "impostor_cooper": {
          "words": 322000,
          "shared_rare_4grams": 694,
          "docs": 2,
          "shared_per_10k_words": 21.553
        },
        "twain_archaic_pastiche": {
          "words": 70000,
          "shared_rare_4grams": 144,
          "docs": 1,
          "shared_per_10k_words": 20.571
        },
        "twain_modern": {
          "words": 269345,
          "shared_rare_4grams": 551,
          "docs": 2,
          "shared_per_10k_words": 20.457
        },
        "fed_hamilton": {
          "words": 98980,
          "shared_rare_4grams": 201,
          "docs": 47,
          "shared_per_10k_words": 20.307
        },
        "fed_disputed": {
          "words": 21176,
          "shared_rare_4grams": 41,
          "docs": 11,
          "shared_per_10k_words": 19.362
        },
        "impostor_dickens": {
          "words": 358000,
          "shared_rare_4grams": 674,
          "docs": 1,
          "shared_per_10k_words": 18.827
        },
        "impostor_emerson": {
          "words": 74000,
          "shared_rare_4grams": 139,
          "docs": 1,
          "shared_per_10k_words": 18.784
        },
        "impostor_hawthorne": {
          "words": 232000,
          "shared_rare_4grams": 434,
          "docs": 2,
          "shared_per_10k_words": 18.707
        },
        "fed_jay": {
          "words": 5352,
          "shared_rare_4grams": 10,
          "docs": 3,
          "shared_per_10k_words": 18.685
        },
        "bleak_house_esther": {
          "words": 202000,
          "shared_rare_4grams": 371,
          "docs": 1,
          "shared_per_10k_words": 18.366
        },
        "impostor_melville": {
          "words": 215667,
          "shared_rare_4grams": 294,
          "docs": 1,
          "shared_per_10k_words": 13.632
        },
        "bleak_house_omniscient": {
          "words": 152000,
          "shared_rare_4grams": 195,
          "docs": 1,
          "shared_per_10k_words": 12.829
        },
        "fed_joint": {
          "words": 5552,
          "shared_rare_4grams": 6,
          "docs": 3,
          "shared_per_10k_words": 10.807
        },
        "impostor_longfellow": {
          "words": 42000,
          "shared_rare_4grams": 35,
          "docs": 1,
          "shared_per_10k_words": 8.333
        }
      },
      "top_25_docs": [
        {
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "author_class": "pratt",
          "words": 56000,
          "shared_rare_4grams": 3372,
          "shared_per_10k_words": 602.143
        },
        {
          "doc_id": "joseph_smith_dictated__pooled",
          "author_class": "joseph_smith_dictated",
          "words": 102000,
          "shared_rare_4grams": 3798,
          "shared_per_10k_words": 372.353
        },
        {
          "doc_id": "phelps__pooled",
          "author_class": "phelps",
          "words": 3613,
          "shared_rare_4grams": 109,
          "shared_per_10k_words": 301.688
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "author_class": "kjv_1769",
          "words": 18000,
          "shared_rare_4grams": 505,
          "shared_per_10k_words": 280.556
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_mark",
          "author_class": "kjv_1769",
          "words": 14000,
          "shared_rare_4grams": 363,
          "shared_per_10k_words": 259.286
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_luke",
          "author_class": "kjv_1769",
          "words": 25770,
          "shared_rare_4grams": 607,
          "shared_per_10k_words": 235.545
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "author_class": "kjv_1769",
          "words": 23695,
          "shared_rare_4grams": 558,
          "shared_per_10k_words": 235.493
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "author_class": "kjv_1769",
          "words": 24000,
          "shared_rare_4grams": 529,
          "shared_per_10k_words": 220.417
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_revelation",
          "author_class": "kjv_1769",
          "words": 12000,
          "shared_rare_4grams": 253,
          "shared_per_10k_words": 210.833
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_malachi",
          "author_class": "kjv_1769",
          "words": 1784,
          "shared_rare_4grams": 37,
          "shared_per_10k_words": 207.399
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_joel",
          "author_class": "kjv_1769",
          "words": 2000,
          "shared_rare_4grams": 40,
          "shared_per_10k_words": 200.0
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_colossians",
          "author_class": "kjv_1769",
          "words": 1981,
          "shared_rare_4grams": 39,
          "shared_per_10k_words": 196.87
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_peter",
          "author_class": "kjv_1769",
          "words": 1555,
          "shared_rare_4grams": 29,
          "shared_per_10k_words": 186.495
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_1_john",
          "author_class": "kjv_1769",
          "words": 2000,
          "shared_rare_4grams": 36,
          "shared_per_10k_words": 180.0
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_corinthians",
          "author_class": "kjv_1769",
          "words": 6000,
          "shared_rare_4grams": 108,
          "shared_per_10k_words": 180.0
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_zechariah",
          "author_class": "kjv_1769",
          "words": 6000,
          "shared_rare_4grams": 104,
          "shared_per_10k_words": 173.333
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "author_class": "kjv_1769",
          "words": 42000,
          "shared_rare_4grams": 725,
          "shared_per_10k_words": 172.619
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "author_class": "kjv_1769",
          "words": 36000,
          "shared_rare_4grams": 610,
          "shared_per_10k_words": 169.444
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "author_class": "kjv_1769",
          "words": 28000,
          "shared_rare_4grams": 474,
          "shared_per_10k_words": 169.286
        },
        {
          "doc_id": "cowdery__pooled",
          "author_class": "cowdery",
          "words": 20000,
          "shared_rare_4grams": 327,
          "shared_per_10k_words": 163.5
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_esther",
          "author_class": "kjv_1769",
          "words": 5695,
          "shared_rare_4grams": 93,
          "shared_per_10k_words": 163.301
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_1_corinthians",
          "author_class": "kjv_1769",
          "words": 8000,
          "shared_rare_4grams": 130,
          "shared_per_10k_words": 162.5
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_timothy",
          "author_class": "kjv_1769",
          "words": 1668,
          "shared_rare_4grams": 26,
          "shared_per_10k_words": 155.875
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_james",
          "author_class": "kjv_1769",
          "words": 2000,
          "shared_rare_4grams": 31,
          "shared_per_10k_words": 155.0
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "author_class": "kjv_1769",
          "words": 38000,
          "shared_rare_4grams": 588,
          "shared_per_10k_words": 154.737
        }
      ]
    },
    "pca_2d": {
      "explained_variance_ratio": [
        0.1094,
        0.0636
      ],
      "points": [
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0000",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.393,
          "pc2": 3.615
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0001",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.011,
          "pc2": 2.58
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0003",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.481,
          "pc2": 2.688
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0005",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.994,
          "pc2": 2.471
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0006",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.186,
          "pc2": 1.571
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0008",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.107,
          "pc2": 0.347
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0010",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.935,
          "pc2": -1.423
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0012",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.33,
          "pc2": -2.718
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0013",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.39,
          "pc2": -0.87
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0015",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.523,
          "pc2": -3.358
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0017",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.678,
          "pc2": -2.237
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0018",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.925,
          "pc2": -4.041
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0020",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.053,
          "pc2": -4.126
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0022",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.163,
          "pc2": -1.699
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0024",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.331,
          "pc2": -1.838
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0025",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.275,
          "pc2": 1.099
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0027",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.34,
          "pc2": 3.303
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0029",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.753,
          "pc2": -4.39
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0031",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.569,
          "pc2": 2.111
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0032",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.022,
          "pc2": 8.753
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0034",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.102,
          "pc2": -1.288
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0036",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.952,
          "pc2": 9.153
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0037",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.157,
          "pc2": 7.56
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0039",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.03,
          "pc2": 2.835
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0041",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.25,
          "pc2": 2.041
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0043",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.067,
          "pc2": 8.271
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0044",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.139,
          "pc2": -1.137
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0046",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.662,
          "pc2": 0.97
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0048",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.119,
          "pc2": 0.097
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0050",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.55,
          "pc2": 3.263
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0051",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.269,
          "pc2": 6.978
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0053",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.054,
          "pc2": 2.054
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0055",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.288,
          "pc2": 4.351
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0056",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.642,
          "pc2": 4.597
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0058",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.161,
          "pc2": 1.074
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0060",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.514,
          "pc2": -0.204
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0062",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.014,
          "pc2": -4.299
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0063",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.063,
          "pc2": -4.735
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0065",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.809,
          "pc2": -0.81
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0067",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 2.971,
          "pc2": -4.057
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0068",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.657,
          "pc2": 2.842
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0070",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.997,
          "pc2": 5.752
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0072",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 2.785,
          "pc2": 8.826
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0074",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 2.678,
          "pc2": 9.955
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0075",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.391,
          "pc2": 10.164
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0077",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.24,
          "pc2": 7.341
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0079",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.695,
          "pc2": 7.515
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0081",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.526,
          "pc2": 3.36
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0082",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.225,
          "pc2": 10.743
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0084",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.603,
          "pc2": 8.512
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0086",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.508,
          "pc2": 8.17
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0087",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 10.223,
          "pc2": 0.104
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0089",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.078,
          "pc2": 5.518
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0091",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.25,
          "pc2": -2.179
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0093",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.636,
          "pc2": 5.392
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0094",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.694,
          "pc2": 8.479
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0096",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.328,
          "pc2": 7.83
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0098",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.176,
          "pc2": -4.796
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0100",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 9.1,
          "pc2": -3.061
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0101",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 9.511,
          "pc2": -2.259
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0103",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.114,
          "pc2": -1.438
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0105",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.364,
          "pc2": 7.032
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0106",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.776,
          "pc2": 7.205
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0108",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.903,
          "pc2": -3.751
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0110",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.929,
          "pc2": -1.108
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0112",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.326,
          "pc2": 4.855
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0113",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.519,
          "pc2": 6.441
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0115",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.644,
          "pc2": 1.094
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0117",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.557,
          "pc2": -2.566
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0119",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.693,
          "pc2": -4.133
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.793,
          "pc2": 0.424
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.607,
          "pc2": -1.414
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.15,
          "pc2": 0.772
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -0.513,
          "pc2": 1.642
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_leviticus__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_leviticus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.759,
          "pc2": 1.062
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0001",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.747,
          "pc2": 3.806
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0010",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.145,
          "pc2": 0.8
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_deuteronomy__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.574,
          "pc2": -0.127
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_deuteronomy__c0013",
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.224,
          "pc2": 0.443
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_judges__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_judges",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.554,
          "pc2": 5.256
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.12,
          "pc2": -1.035
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.406,
          "pc2": 0.636
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_samuel__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.266,
          "pc2": -0.06
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_kings__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.283,
          "pc2": 2.067
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_kings__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.531,
          "pc2": 2.528
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_chronicles__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.293,
          "pc2": 6.412
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0002",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.934,
          "pc2": 3.029
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0012",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.166,
          "pc2": 4.425
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_esther__c0001",
          "doc_id": "kjv_1769__kjv__1611__old_testament_esther",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.354,
          "pc2": 0.905
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_job__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_job",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.239,
          "pc2": -4.018
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0008",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.121,
          "pc2": -3.595
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0017",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.473,
          "pc2": -6.105
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_proverbs__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_proverbs",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -1.798,
          "pc2": -4.126
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0005",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.149,
          "pc2": 0.695
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0014",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.799,
          "pc2": -2.973
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.411,
          "pc2": -1.904
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0016",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.537,
          "pc2": 0.505
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 6.588,
          "pc2": -2.32
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0013",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 6.414,
          "pc2": -1.298
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_daniel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_daniel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.207,
          "pc2": 2.155
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_zechariah__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_zechariah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.525,
          "pc2": -1.582
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_matthew__c0006",
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.775,
          "pc2": -3.446
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_mark__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_mark",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.667,
          "pc2": 0.198
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_luke__c0006",
          "doc_id": "kjv_1769__kjv__1611__new_testament_luke",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.526,
          "pc2": -5.184
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_john__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.111,
          "pc2": -4.936
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_acts__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.096,
          "pc2": 1.997
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_romans__c0001",
          "doc_id": "kjv_1769__kjv__1611__new_testament_romans",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.918,
          "pc2": -4.967
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_2_corinthians__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_corinthians",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.347,
          "pc2": -6.556
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_hebrews__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_hebrews",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.829,
          "pc2": -0.733
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_revelation__c0005",
          "doc_id": "kjv_1769__kjv__1611__new_testament_revelation",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.083,
          "pc2": 0.638
        },
        {
          "chunk_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815__c0000",
          "doc_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1815,
          "pc1": -0.323,
          "pc2": 3.525
        },
        {
          "chunk_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811__c0001",
          "doc_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1811,
          "pc1": 1.096,
          "pc2": 0.813
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0001",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -1.544,
          "pc2": 6.633
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0007",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -1.317,
          "pc2": 6.17
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0014",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -1.627,
          "pc2": 6.02
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0020",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.52,
          "pc2": 6.623
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle__c0001",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -0.802,
          "pc2": 4.075
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle__c0003",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -2.169,
          "pc2": 4.411
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0006",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.29,
          "pc2": 1.055
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0012",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.357,
          "pc2": -0.067
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0019",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.441,
          "pc2": 1.114
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0025",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.655,
          "pc2": -0.173
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0032",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.145,
          "pc2": -0.404
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0038",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.793,
          "pc2": 0.885
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0003",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": 0.379,
          "pc2": 5.167
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0009",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": 0.261,
          "pc2": -1.116
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775__c0006",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1775,
          "pc1": 0.45,
          "pc2": -0.549
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0005",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.146,
          "pc2": 4.847
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0012",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.074,
          "pc2": 5.071
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0018",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.698,
          "pc2": 7.329
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0001",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.803,
          "pc2": 1.007
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0007",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 0.142,
          "pc2": 0.064
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0014",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.071,
          "pc2": 0.293
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0021",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.545,
          "pc2": -1.696
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0027",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.525,
          "pc2": -4.02
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0034",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.285,
          "pc2": 1.182
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0040",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.309,
          "pc2": 4.9
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0047",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -2.047,
          "pc2": 0.375
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0053",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 1.742,
          "pc2": -4.747
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0006",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 2.407,
          "pc2": -0.695
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0012",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.505,
          "pc2": -2.995
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0019",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -1.658,
          "pc2": -2.845
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0025",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.255,
          "pc2": -4.065
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0032",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.196,
          "pc2": -2.874
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0038",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.059,
          "pc2": -1.176
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0045",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.755,
          "pc2": -3.29
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0051",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.811,
          "pc2": -5.261
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0058",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.292,
          "pc2": -2.747
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0064",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.034,
          "pc2": -3.712
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0071",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.511,
          "pc2": -3.896
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0077",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -1.712,
          "pc2": -2.192
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0084",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -2.223,
          "pc2": -3.932
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0002",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 2.854,
          "pc2": 2.572
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0009",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 1.168,
          "pc2": 3.254
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0016",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": -3.917,
          "pc2": 2.138
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0000",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -2.216,
          "pc2": -2.647
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0001",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.363,
          "pc2": -7.015
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0002",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.201,
          "pc2": -8.656
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0000",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 0.498,
          "pc2": 0.561
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0002",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -2.828,
          "pc2": 0.028
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0004",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -3.418,
          "pc2": -4.397
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0006",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -2.106,
          "pc2": -2.65
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0008",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -1.046,
          "pc2": -4.803
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0010",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.753,
          "pc2": -5.752
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0012",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 7.832,
          "pc2": -5.634
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0014",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 7.361,
          "pc2": -7.313
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0016",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 2.772,
          "pc2": -3.656
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0018",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.698,
          "pc2": -6.193
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0020",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.425,
          "pc2": -6.984
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0022",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.628,
          "pc2": -7.18
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0025",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.014,
          "pc2": -7.983
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0027",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.147,
          "pc2": -4.692
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0029",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.49,
          "pc2": -4.844
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0031",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.166,
          "pc2": -4.399
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0033",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.868,
          "pc2": -2.99
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0035",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -0.002,
          "pc2": -1.798
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0037",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.199,
          "pc2": -4.252
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0039",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 3.965,
          "pc2": -3.772
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0041",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 2.843,
          "pc2": -4.076
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0043",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.347,
          "pc2": -5.346
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0045",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.573,
          "pc2": -3.344
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0047",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.492,
          "pc2": -4.756
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0050",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -1.04,
          "pc2": 1.845
        },
        {
          "chunk_id": "rigdon_early__pooled__c0000",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1838,
          "pc1": -4.552,
          "pc2": -0.904
        },
        {
          "chunk_id": "rigdon_early__pooled__c0001",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1838,
          "pc1": -4.616,
          "pc2": -1.923
        },
        {
          "chunk_id": "rigdon_early__pooled__c0002",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1838,
          "pc1": -0.587,
          "pc2": -3.555
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0000",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.422,
          "pc2": 4.003
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0001",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.082,
          "pc2": 4.482
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0002",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.562,
          "pc2": 3.355
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0003",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.119,
          "pc2": 1.005
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0004",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.616,
          "pc2": -0.62
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0005",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.739,
          "pc2": 1.09
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0006",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.303,
          "pc2": 1.471
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0007",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.385,
          "pc2": 2.216
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0008",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.374,
          "pc2": -0.127
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0009",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.056,
          "pc2": 3.79
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0010",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.464,
          "pc2": 1.679
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0011",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.186,
          "pc2": 2.575
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0012",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.394,
          "pc2": 3.443
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0013",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.353,
          "pc2": -1.059
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0014",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.244,
          "pc2": 1.996
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0015",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.513,
          "pc2": -0.828
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0016",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.589,
          "pc2": -0.202
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0017",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.858,
          "pc2": 1.093
        },
        {
          "chunk_id": "cowdery__pooled__c0000",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.035,
          "pc2": -2.657
        },
        {
          "chunk_id": "cowdery__pooled__c0001",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.906,
          "pc2": -0.968
        },
        {
          "chunk_id": "cowdery__pooled__c0002",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.891,
          "pc2": -1.975
        },
        {
          "chunk_id": "cowdery__pooled__c0003",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.702,
          "pc2": -2.028
        },
        {
          "chunk_id": "cowdery__pooled__c0004",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -0.867,
          "pc2": -0.032
        },
        {
          "chunk_id": "cowdery__pooled__c0005",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 2.006,
          "pc2": 0.759
        },
        {
          "chunk_id": "cowdery__pooled__c0006",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -0.708,
          "pc2": -0.691
        },
        {
          "chunk_id": "cowdery__pooled__c0007",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -5.453,
          "pc2": 0.393
        },
        {
          "chunk_id": "cowdery__pooled__c0008",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -5.046,
          "pc2": -0.827
        },
        {
          "chunk_id": "cowdery__pooled__c0009",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 0.783,
          "pc2": -3.026
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0000",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -4.245,
          "pc2": -0.47
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0005",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -3.731,
          "pc2": -0.679
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0011",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -5.434,
          "pc2": -2.192
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0017",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -3.875,
          "pc2": -1.805
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0003",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -0.819,
          "pc2": 1.949
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0008",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -0.697,
          "pc2": 0.011
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0014",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.395,
          "pc2": -0.838
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0020",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.615,
          "pc2": -0.6
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0026",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": 2.596,
          "pc2": -5.775
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0003",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.175,
          "pc2": 1.053
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0009",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": 1.44,
          "pc2": -4.487
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0015",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -2.979,
          "pc2": 2.329
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0021",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.906,
          "pc2": 1.693
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0026",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.961,
          "pc2": 0.417
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0032",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.121,
          "pc2": 1.063
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0038",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.324,
          "pc2": 0.13
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0044",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.916,
          "pc2": 1.671
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0049",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.396,
          "pc2": 1.807
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0055",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.183,
          "pc2": 0.928
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0061",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.688,
          "pc2": 2.63
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0067",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -6.701,
          "pc2": -0.77
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0072",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.913,
          "pc2": 0.358
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0078",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.576,
          "pc2": -1.754
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0005",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -4.514,
          "pc2": -1.908
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0011",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -2.69,
          "pc2": -1.229
        },
        {
          "chunk_id": "phelps__pooled__c0000",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -3.041,
          "pc2": -2.819
        },
        {
          "chunk_id": "phelps__pooled__c0001",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": 0.166,
          "pc2": -3.617
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0000",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.109,
          "pc2": 1.108
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0001",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.718,
          "pc2": 2.457
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0002",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.392,
          "pc2": 1.032
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0004",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -6.691,
          "pc2": -0.816
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0005",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.708,
          "pc2": -0.774
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0006",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.707,
          "pc2": 1.765
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0008",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -1.077,
          "pc2": 0.095
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0009",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.263,
          "pc2": -0.132
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0010",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.635,
          "pc2": -0.552
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0012",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.342,
          "pc2": 2.084
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0013",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.878,
          "pc2": 0.469
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0015",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.047,
          "pc2": 2.05
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0016",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.523,
          "pc2": 4.701
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0017",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.207,
          "pc2": 2.753
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0019",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.302,
          "pc2": 1.072
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0020",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -0.528,
          "pc2": -0.163
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0021",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -0.214,
          "pc2": 0.615
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0023",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.763,
          "pc2": -0.795
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0024",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.602,
          "pc2": 0.465
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0026",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.893,
          "pc2": -0.678
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0000",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -7.36,
          "pc2": -0.307
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0015",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.388,
          "pc2": 0.463
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0030",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -4.997,
          "pc2": -2.307
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0045",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -6.083,
          "pc2": 0.853
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0060",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -4.743,
          "pc2": -5.324
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0076",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -6.267,
          "pc2": -0.175
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0004",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.497,
          "pc2": 1.291
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0019",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -5.854,
          "pc2": 0.526
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0034",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -4.974,
          "pc2": -0.492
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0050",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.342,
          "pc2": 1.971
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0065",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -4.865,
          "pc2": 1.26
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0006",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -7.066,
          "pc2": -0.129
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0021",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.733,
          "pc2": -2.537
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0037",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.995,
          "pc2": -0.343
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0052",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.706,
          "pc2": -1.573
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0067",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.385,
          "pc2": -1.643
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0082",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.4,
          "pc2": -2.134
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0098",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.922,
          "pc2": -1.981
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0113",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.415,
          "pc2": -3.83
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0128",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.187,
          "pc2": -4.104
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0143",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.406,
          "pc2": -4.4
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0159",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.903,
          "pc2": -4.474
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0174",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.784,
          "pc2": -2.371
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0010",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -4.167,
          "pc2": -4.217
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0025",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -5.251,
          "pc2": -4.134
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0004",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.737,
          "pc2": -0.549
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0019",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.488,
          "pc2": -2.214
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0034",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.192,
          "pc2": -0.727
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0049",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.374,
          "pc2": -0.174
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0065",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -4.57,
          "pc2": -1.536
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0006",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -6.626,
          "pc2": -1.288
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0021",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -3.746,
          "pc2": -3.715
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0036",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -6.127,
          "pc2": -2.013
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0010",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -4.911,
          "pc2": 1.068
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0025",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -5.4,
          "pc2": 0.945
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0040",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -6.311,
          "pc2": 0.525
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0055",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -6.897,
          "pc2": 2.747
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0010",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -4.349,
          "pc2": -1.138
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0025",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.227,
          "pc2": -0.166
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0040",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.429,
          "pc2": 0.88
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0055",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.414,
          "pc2": 0.742
        },
        {
          "chunk_id": "impostor__longfellow__1849__kavanagh__c0006",
          "doc_id": "impostor__longfellow__1849__kavanagh",
          "plot_group": "impostors_19c",
          "author_class": "impostor_longfellow",
          "year": 1849,
          "pc1": -6.445,
          "pc2": 0.828
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0000",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -3.604,
          "pc2": 0.781
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0015",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.707,
          "pc2": -3.058
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0030",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.979,
          "pc2": -0.938
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0046",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -7.441,
          "pc2": -2.145
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0061",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.17,
          "pc2": -1.46
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0076",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.615,
          "pc2": -0.635
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0091",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.912,
          "pc2": 0.003
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0107",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -3.975,
          "pc2": -1.209
        }
      ]
    }
  }
}
```

## 4. Falsification & Confounders
- When pseudo-biblical controls and KJV are EXCLUDED, classifiers can mistake shared biblical register for authorship; comparing 'without_pb' vs 'with_pb_and_kjv' directly measures this register confound.
- Rare 4-gram text reuse reflects shared idiom, biblical phrasing, or direct cultural exposure — it is NOT a standalone authorship proof without distinguishing KJV-mediated idioms from non-biblical borrowings.
- Bayesian posterior probabilities depend strongly on P(UNKNOWN) prior and Dirichlet overdispersion concentration; the full sensitivity sweep is reported transparently instead of a single point estimate.
