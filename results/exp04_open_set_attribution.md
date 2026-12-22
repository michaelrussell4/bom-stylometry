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
```

## 3. Primary Results
```json
{
  "raw": {
    "cosine_delta_without_pb": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7377,
        "phelps": 0.9901,
        "cowdery": 0.9907,
        "joseph_smith_holograph": 1.0033,
        "rigdon_early": 1.0277,
        "ethan_smith": 1.0614,
        "spalding": 1.1211,
        "pratt": 1.2445
      },
      "cutoff": 1.2658,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.8881,
        "rigdon_early": 0.0299,
        "ethan_smith": 0.0299,
        "cowdery": 0.0299,
        "spalding": 0.0224
      }
    },
    "cosine_delta_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "kjv_1769": 0.7847,
        "joseph_smith_dictated": 0.7888,
        "pseudo_biblical": 0.854,
        "cowdery": 1.045,
        "rigdon_early": 1.0515,
        "joseph_smith_holograph": 1.0522,
        "phelps": 1.0682,
        "ethan_smith": 1.1248,
        "spalding": 1.1641,
        "pratt": 1.3066
      },
      "cutoff": 1.0796,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.4104,
        "pseudo_biblical": 0.2985,
        "kjv_1769": 0.2687,
        "cowdery": 0.0075,
        "rigdon_early": 0.0075,
        "joseph_smith_holograph": 0.0075
      }
    },
    "cosine_delta_char4_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "kjv_1769": 0.7608,
        "joseph_smith_dictated": 0.7832,
        "pseudo_biblical": 0.848,
        "cowdery": 1.0209,
        "rigdon_early": 1.0275,
        "joseph_smith_holograph": 1.0452,
        "phelps": 1.0704,
        "ethan_smith": 1.1018,
        "spalding": 1.1946,
        "pratt": 1.3268
      },
      "cutoff": 1.105
    },
    "general_impostors_without_pb": {
      "cowdery": {
        "mean": 0.4291,
        "median": 0.4375,
        "p90": 0.5387,
        "frac_ge_0_6": 0.025,
        "scores": [
          0.375,
          0.312,
          0.625,
          0.5,
          0.487,
          0.537,
          0.45,
          0.512,
          0.55,
          0.225,
          0.487,
          0.438,
          0.525,
          0.25,
          0.487,
          0.537,
          0.512,
          0.362,
          0.425,
          0.263,
          0.425,
          0.312,
          0.512,
          0.275,
          0.35,
          0.325,
          0.312,
          0.425,
          0.438,
          0.5,
          0.525,
          0.5,
          0.325,
          0.35,
          0.575,
          0.312,
          0.588,
          0.312,
          0.537,
          0.4
        ]
      },
      "ethan_smith": {
        "mean": 0.3391,
        "median": 0.3125,
        "p90": 0.6163,
        "frac_ge_0_6": 0.125,
        "scores": [
          0.15,
          0.1,
          0.65,
          0.325,
          0.125,
          0.475,
          0.438,
          0.75,
          0.662,
          0.225,
          0.35,
          0.225,
          0.463,
          0.275,
          0.55,
          0.438,
          0.312,
          0.2,
          0.475,
          0.475,
          0.613,
          0.075,
          0.225,
          0.212,
          0.263,
          0.325,
          0.212,
          0.312,
          0.275,
          0.138,
          0.65,
          0.4,
          0.15,
          0.15,
          0.463,
          0.287,
          0.412,
          0.138,
          0.312,
          0.287
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.7212,
        "median": 0.7875,
        "p90": 0.915,
        "frac_ge_0_6": 0.725,
        "scores": [
          0.662,
          0.525,
          0.938,
          0.775,
          0.875,
          0.85,
          0.775,
          0.938,
          0.912,
          0.637,
          0.787,
          0.787,
          0.762,
          0.45,
          0.9,
          0.662,
          0.85,
          0.9,
          0.613,
          0.787,
          0.825,
          0.787,
          0.762,
          0.525,
          0.362,
          0.275,
          0.338,
          0.412,
          0.575,
          0.825,
          0.863,
          0.55,
          0.912,
          0.812,
          0.963,
          0.512,
          0.95,
          0.487,
          0.875,
          0.85
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.3812,
        "median": 0.325,
        "p90": 0.79,
        "frac_ge_0_6": 0.15,
        "scores": [
          0.2,
          0.188,
          0.312,
          0.362,
          0.388,
          0.438,
          0.263,
          0.787,
          0.875,
          0.425,
          0.225,
          0.275,
          0.425,
          0.163,
          0.237,
          0.138,
          0.562,
          0.338,
          0.15,
          0.3,
          0.45,
          0.562,
          0.825,
          0.125,
          0.237,
          0.15,
          0.237,
          0.125,
          0.225,
          0.45,
          0.525,
          0.15,
          0.812,
          0.537,
          0.475,
          0.338,
          0.775,
          0.163,
          0.15,
          0.887
        ]
      },
      "phelps": {
        "mean": 0.4516,
        "median": 0.4437,
        "p90": 0.67,
        "frac_ge_0_6": 0.175,
        "scores": [
          0.388,
          0.287,
          0.812,
          0.475,
          0.588,
          0.738,
          0.588,
          0.825,
          0.65,
          0.562,
          0.212,
          0.35,
          0.575,
          0.25,
          0.438,
          0.3,
          0.575,
          0.35,
          0.263,
          0.412,
          0.662,
          0.588,
          0.5,
          0.35,
          0.275,
          0.113,
          0.188,
          0.237,
          0.425,
          0.45,
          0.475,
          0.25,
          0.5,
          0.287,
          0.588,
          0.312,
          0.775,
          0.263,
          0.575,
          0.613
        ]
      },
      "pratt": {
        "mean": 0.2556,
        "median": 0.2562,
        "p90": 0.3763,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.125,
          0.2,
          0.388,
          0.263,
          0.263,
          0.312,
          0.338,
          0.487,
          0.362,
          0.138,
          0.2,
          0.25,
          0.3,
          0.275,
          0.4,
          0.275,
          0.25,
          0.113,
          0.287,
          0.263,
          0.375,
          0.15,
          0.225,
          0.212,
          0.25,
          0.188,
          0.263,
          0.263,
          0.212,
          0.2,
          0.2,
          0.138,
          0.188,
          0.15,
          0.338,
          0.188,
          0.338,
          0.15,
          0.312,
          0.4
        ]
      },
      "rigdon_early": {
        "mean": 0.3506,
        "median": 0.325,
        "p90": 0.545,
        "frac_ge_0_6": 0.1,
        "scores": [
          0.113,
          0.188,
          0.475,
          0.45,
          0.388,
          0.525,
          0.125,
          0.75,
          0.637,
          0.2,
          0.312,
          0.225,
          0.275,
          0.225,
          0.613,
          0.212,
          0.45,
          0.35,
          0.338,
          0.275,
          0.237,
          0.475,
          0.4,
          0.25,
          0.075,
          0.212,
          0.425,
          0.25,
          0.362,
          0.312,
          0.362,
          0.4,
          0.287,
          0.263,
          0.512,
          0.212,
          0.8,
          0.062,
          0.537,
          0.463
        ]
      },
      "spalding": {
        "mean": 0.1541,
        "median": 0.1187,
        "p90": 0.2663,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.087,
          0.05,
          0.125,
          0.087,
          0.113,
          0.125,
          0.263,
          0.1,
          0.175,
          0.037,
          0.263,
          0.237,
          0.2,
          0.4,
          0.225,
          0.3,
          0.062,
          0.1,
          0.463,
          0.25,
          0.212,
          0.025,
          0.062,
          0.237,
          0.338,
          0.225,
          0.212,
          0.1,
          0.125,
          0.037,
          0.163,
          0.188,
          0.075,
          0.037,
          0.062,
          0.062,
          0.062,
          0.113,
          0.062,
          0.1
        ]
      }
    },
    "general_impostors_with_pb_and_kjv": {
      "cowdery": {
        "mean": 0.1512,
        "median": 0.1375,
        "p90": 0.215,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.212,
          0.125,
          0.138,
          0.2,
          0.263,
          0.212,
          0.113,
          0.312,
          0.15,
          0.188,
          0.212,
          0.138,
          0.075,
          0.05,
          0.138,
          0.175,
          0.212,
          0.1,
          0.2,
          0.062,
          0.138,
          0.125,
          0.237,
          0.05,
          0.138,
          0.175,
          0.075,
          0.138,
          0.125,
          0.075,
          0.212,
          0.237,
          0.2,
          0.025,
          0.1,
          0.175,
          0.175,
          0.113,
          0.2,
          0.062
        ]
      },
      "ethan_smith": {
        "mean": 0.0741,
        "median": 0.0688,
        "p90": 0.1388,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.013,
          0.062,
          0.163,
          0.025,
          0.037,
          0.163,
          0.037,
          0.15,
          0.113,
          0.1,
          0.075,
          0.025,
          0.05,
          0.1,
          0.075,
          0.075,
          0.087,
          0.062,
          0.138,
          0.05,
          0.163,
          0.025,
          0.025,
          0.037,
          0.037,
          0.138,
          0.125,
          0.138,
          0.013,
          0.037,
          0.1,
          0.138,
          0.037,
          0.013,
          0.113,
          0.075,
          0.037,
          0.013,
          0.013,
          0.087
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.4459,
        "median": 0.4812,
        "p90": 0.6788,
        "frac_ge_0_6": 0.275,
        "scores": [
          0.35,
          0.275,
          0.575,
          0.475,
          0.713,
          0.575,
          0.487,
          0.8,
          0.762,
          0.512,
          0.475,
          0.412,
          0.487,
          0.138,
          0.525,
          0.225,
          0.65,
          0.65,
          0.263,
          0.225,
          0.45,
          0.65,
          0.512,
          0.15,
          0.225,
          0.087,
          0.163,
          0.113,
          0.362,
          0.562,
          0.637,
          0.2,
          0.8,
          0.625,
          0.613,
          0.263,
          0.575,
          0.138,
          0.675,
          0.463
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.1388,
        "median": 0.0875,
        "p90": 0.3588,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.075,
          0.087,
          0.062,
          0.037,
          0.3,
          0.212,
          0.05,
          0.175,
          0.35,
          0.2,
          0.013,
          0.1,
          0.087,
          0.013,
          0.05,
          0.0,
          0.163,
          0.125,
          0.025,
          0.113,
          0.062,
          0.438,
          0.463,
          0.025,
          0.062,
          0.025,
          0.062,
          0.025,
          0.025,
          0.113,
          0.225,
          0.013,
          0.575,
          0.175,
          0.15,
          0.113,
          0.25,
          0.05,
          0.025,
          0.438
        ]
      },
      "phelps": {
        "mean": 0.1644,
        "median": 0.1313,
        "p90": 0.3263,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.113,
          0.075,
          0.325,
          0.138,
          0.275,
          0.338,
          0.15,
          0.388,
          0.287,
          0.438,
          0.125,
          0.087,
          0.138,
          0.025,
          0.087,
          0.125,
          0.287,
          0.212,
          0.05,
          0.075,
          0.263,
          0.188,
          0.2,
          0.075,
          0.075,
          0.0,
          0.062,
          0.05,
          0.15,
          0.188,
          0.25,
          0.075,
          0.087,
          0.062,
          0.113,
          0.087,
          0.412,
          0.062,
          0.175,
          0.263
        ]
      },
      "pratt": {
        "mean": 0.0769,
        "median": 0.0625,
        "p90": 0.1263,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.037,
          0.062,
          0.125,
          0.1,
          0.062,
          0.1,
          0.113,
          0.138,
          0.138,
          0.037,
          0.075,
          0.025,
          0.05,
          0.025,
          0.05,
          0.087,
          0.062,
          0.037,
          0.087,
          0.037,
          0.05,
          0.037,
          0.075,
          0.062,
          0.037,
          0.075,
          0.138,
          0.05,
          0.125,
          0.1,
          0.087,
          0.037,
          0.125,
          0.062,
          0.05,
          0.1,
          0.188,
          0.037,
          0.125,
          0.062
        ]
      },
      "pseudo_biblical": {
        "mean": 0.2866,
        "median": 0.2875,
        "p90": 0.3625,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.362,
          0.275,
          0.312,
          0.325,
          0.25,
          0.188,
          0.312,
          0.388,
          0.325,
          0.275,
          0.275,
          0.275,
          0.362,
          0.338,
          0.35,
          0.225,
          0.325,
          0.3,
          0.325,
          0.4,
          0.2,
          0.25,
          0.263,
          0.225,
          0.3,
          0.275,
          0.138,
          0.287,
          0.3,
          0.312,
          0.3,
          0.188,
          0.263,
          0.287,
          0.388,
          0.212,
          0.325,
          0.225,
          0.275,
          0.263
        ]
      },
      "rigdon_early": {
        "mean": 0.1259,
        "median": 0.1187,
        "p90": 0.2388,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.025,
          0.087,
          0.1,
          0.15,
          0.237,
          0.237,
          0.062,
          0.25,
          0.225,
          0.062,
          0.125,
          0.05,
          0.025,
          0.075,
          0.125,
          0.05,
          0.125,
          0.125,
          0.113,
          0.037,
          0.037,
          0.312,
          0.25,
          0.062,
          0.025,
          0.05,
          0.175,
          0.1,
          0.138,
          0.175,
          0.225,
          0.237,
          0.037,
          0.1,
          0.125,
          0.1,
          0.25,
          0.037,
          0.175,
          0.138
        ]
      },
      "spalding": {
        "mean": 0.0281,
        "median": 0.0125,
        "p90": 0.1,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.037,
          0.0,
          0.013,
          0.013,
          0.025,
          0.0,
          0.013,
          0.0,
          0.0,
          0.013,
          0.013,
          0.013,
          0.0,
          0.037,
          0.0,
          0.113,
          0.0,
          0.025,
          0.15,
          0.025,
          0.05,
          0.013,
          0.025,
          0.1,
          0.075,
          0.15,
          0.1,
          0.013,
          0.0,
          0.013,
          0.037,
          0.037,
          0.0,
          0.013,
          0.0,
          0.0,
          0.0,
          0.0,
          0.013,
          0.0
        ]
      },
      "kjv_1769": {
        "mean": 0.4503,
        "median": 0.4563,
        "p90": 0.6138,
        "frac_ge_0_6": 0.2,
        "scores": [
          0.6,
          0.362,
          0.7,
          0.475,
          0.588,
          0.613,
          0.738,
          0.613,
          0.338,
          0.425,
          0.375,
          0.412,
          0.537,
          0.2,
          0.375,
          0.275,
          0.562,
          0.525,
          0.35,
          0.463,
          0.475,
          0.438,
          0.537,
          0.225,
          0.188,
          0.212,
          0.287,
          0.3,
          0.312,
          0.45,
          0.512,
          0.375,
          0.613,
          0.463,
          0.55,
          0.338,
          0.537,
          0.4,
          0.65,
          0.625
        ]
      }
    },
    "bayesian_prior_sensitivity": [
      {
        "prior_unknown": 0.05,
        "mean_posterior": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.339,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0056,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6479
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3358,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0075,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6493
        }
      },
      {
        "prior_unknown": 0.1,
        "mean_posterior": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3382,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0056,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6488
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3358,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0075,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6493
        }
      },
      {
        "prior_unknown": 0.25,
        "mean_posterior": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.337,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0056,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6499
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3358,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0075,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6493
        }
      },
      {
        "prior_unknown": 0.5,
        "mean_posterior": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3353,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0056,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6516
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3358,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0075,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6493
        }
      },
      {
        "prior_unknown": 0.75,
        "mean_posterior": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3325,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0056,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6545
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3284,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0075,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6567
        }
      },
      {
        "prior_unknown": 0.9,
        "mean_posterior": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3288,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0056,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6582
        },
        "assigned_chapter_share": {
          "cowdery": 0.0075,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3284,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0075,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6567
        }
      }
    ],
    "rare_4gram_reuse": {
      "bom_rare_4gram_types": 40434,
      "by_class": {
        "joseph_smith_dictated": {
          "words": 102000,
          "shared_rare_4grams": 4121,
          "docs": 1,
          "shared_per_10k_words": 404.02
        },
        "kjv_1769": {
          "words": 750755,
          "shared_rare_4grams": 23655,
          "docs": 55,
          "shared_per_10k_words": 315.083
        },
        "phelps": {
          "words": 18000,
          "shared_rare_4grams": 485,
          "docs": 1,
          "shared_per_10k_words": 269.444
        },
        "cowdery": {
          "words": 20000,
          "shared_rare_4grams": 472,
          "docs": 1,
          "shared_per_10k_words": 236.0
        },
        "pratt": {
          "words": 277958,
          "shared_rare_4grams": 5988,
          "docs": 4,
          "shared_per_10k_words": 215.428
        },
        "pseudo_biblical": {
          "words": 577535,
          "shared_rare_4grams": 6944,
          "docs": 14,
          "shared_per_10k_words": 120.235
        },
        "joseph_smith_holograph": {
          "words": 6000,
          "shared_rare_4grams": 66,
          "docs": 1,
          "shared_per_10k_words": 110.0
        },
        "rigdon_early": {
          "words": 15507,
          "shared_rare_4grams": 168,
          "docs": 1,
          "shared_per_10k_words": 108.338
        },
        "ethan_smith": {
          "words": 53579,
          "shared_rare_4grams": 496,
          "docs": 1,
          "shared_per_10k_words": 92.574
        },
        "spalding": {
          "words": 36000,
          "shared_rare_4grams": 153,
          "docs": 1,
          "shared_per_10k_words": 42.5
        },
        "fed_madison": {
          "words": 29463,
          "shared_rare_4grams": 70,
          "docs": 14,
          "shared_per_10k_words": 23.759
        },
        "impostor_irving": {
          "words": 251711,
          "shared_rare_4grams": 593,
          "docs": 2,
          "shared_per_10k_words": 23.559
        },
        "impostor_cooper": {
          "words": 322000,
          "shared_rare_4grams": 742,
          "docs": 2,
          "shared_per_10k_words": 23.043
        },
        "twain_modern": {
          "words": 269345,
          "shared_rare_4grams": 585,
          "docs": 2,
          "shared_per_10k_words": 21.719
        },
        "twain_archaic_pastiche": {
          "words": 70000,
          "shared_rare_4grams": 151,
          "docs": 1,
          "shared_per_10k_words": 21.571
        },
        "fed_disputed": {
          "words": 21176,
          "shared_rare_4grams": 44,
          "docs": 11,
          "shared_per_10k_words": 20.778
        },
        "impostor_emerson": {
          "words": 74000,
          "shared_rare_4grams": 153,
          "docs": 1,
          "shared_per_10k_words": 20.676
        },
        "fed_hamilton": {
          "words": 98980,
          "shared_rare_4grams": 202,
          "docs": 47,
          "shared_per_10k_words": 20.408
        },
        "impostor_dickens": {
          "words": 358000,
          "shared_rare_4grams": 706,
          "docs": 1,
          "shared_per_10k_words": 19.721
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
          "shared_rare_4grams": 319,
          "docs": 1,
          "shared_per_10k_words": 14.791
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
          "shared_rare_4grams": 8760,
          "shared_per_10k_words": 2433.333
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "author_class": "kjv_1769",
          "words": 23727,
          "shared_rare_4grams": 1901,
          "shared_per_10k_words": 801.197
        },
        {
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "author_class": "pratt",
          "words": 56000,
          "shared_rare_4grams": 4261,
          "shared_per_10k_words": 760.893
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
          "shared_rare_4grams": 4121,
          "shared_per_10k_words": 404.02
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_luke",
          "author_class": "kjv_1769",
          "words": 25986,
          "shared_rare_4grams": 875,
          "shared_per_10k_words": 336.72
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "author_class": "kjv_1769",
          "words": 18000,
          "shared_rare_4grams": 546,
          "shared_per_10k_words": 303.333
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_mark",
          "author_class": "kjv_1769",
          "words": 14000,
          "shared_rare_4grams": 405,
          "shared_per_10k_words": 289.286
        },
        {
          "doc_id": "phelps__pooled",
          "author_class": "phelps",
          "words": 18000,
          "shared_rare_4grams": 485,
          "shared_per_10k_words": 269.444
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "author_class": "kjv_1769",
          "words": 24000,
          "shared_rare_4grams": 630,
          "shared_per_10k_words": 262.5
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
          "shared_rare_4grams": 472,
          "shared_per_10k_words": 236.0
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
          "shared_rare_4grams": 626,
          "shared_per_10k_words": 223.571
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
          "shared_rare_4grams": 910,
          "shared_per_10k_words": 216.667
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
          "shared_rare_4grams": 651,
          "shared_per_10k_words": 203.438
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
        0.1101,
        0.06
      ],
      "points": [
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0000",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.469,
          "pc2": -4.228
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0001",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.465,
          "pc2": -2.666
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0003",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.57,
          "pc2": -4.736
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0005",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.467,
          "pc2": -5.03
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0007",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.294,
          "pc2": -0.867
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0009",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 9.292,
          "pc2": -0.805
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0011",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.785,
          "pc2": 2.955
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0013",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.42,
          "pc2": 4.374
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0015",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.276,
          "pc2": -0.746
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0017",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.33,
          "pc2": 2.932
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0019",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.683,
          "pc2": -0.034
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0021",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.308,
          "pc2": 0.626
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0023",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.04,
          "pc2": 2.418
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0025",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.127,
          "pc2": 4.12
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0026",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.138,
          "pc2": 2.565
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0028",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.769,
          "pc2": 2.693
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0030",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.972,
          "pc2": 0.877
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0032",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.083,
          "pc2": -2.279
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0034",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.967,
          "pc2": -3.508
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0036",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.153,
          "pc2": 4.972
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0038",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.469,
          "pc2": -1.277
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0040",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.361,
          "pc2": -2.459
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0042",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.198,
          "pc2": 0.447
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0044",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.213,
          "pc2": -7.478
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0046",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.013,
          "pc2": -8.898
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0048",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.792,
          "pc2": -3.59
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0050",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.564,
          "pc2": -5.982
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0052",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.606,
          "pc2": -1.132
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0053",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.893,
          "pc2": 4.056
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0055",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.672,
          "pc2": -0.265
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0057",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.108,
          "pc2": 2.256
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0059",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.808,
          "pc2": -4.675
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0061",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.897,
          "pc2": -6.01
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0063",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.52,
          "pc2": -3.38
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0065",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.754,
          "pc2": -7.882
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0067",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.416,
          "pc2": 0.534
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0069",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.573,
          "pc2": -0.337
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0071",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.94,
          "pc2": 5.715
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0073",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.983,
          "pc2": -0.363
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0075",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.94,
          "pc2": 4.098
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0077",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.898,
          "pc2": -1.842
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0079",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.527,
          "pc2": -4.786
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0080",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.975,
          "pc2": -6.223
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0082",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.182,
          "pc2": -9.331
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0084",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.622,
          "pc2": -9.726
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0086",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.552,
          "pc2": -1.469
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0088",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.76,
          "pc2": -8.565
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0090",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.077,
          "pc2": 2.387
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0092",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.127,
          "pc2": -9.214
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0094",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.143,
          "pc2": -8.101
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0096",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.565,
          "pc2": -7.643
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0098",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.875,
          "pc2": -0.315
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0100",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.552,
          "pc2": -0.881
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0102",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.228,
          "pc2": 0.002
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0104",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.399,
          "pc2": -5.533
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0106",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.114,
          "pc2": -8.367
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0107",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.937,
          "pc2": -6.123
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0109",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.598,
          "pc2": 7.356
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0111",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.164,
          "pc2": 0.591
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0113",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.924,
          "pc2": 1.22
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0115",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.702,
          "pc2": 0.655
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0117",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.465,
          "pc2": -3.032
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0119",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.825,
          "pc2": -5.763
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0121",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.326,
          "pc2": 1.199
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0123",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.0,
          "pc2": -2.598
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0125",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.16,
          "pc2": -0.71
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0127",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.981,
          "pc2": -6.723
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0129",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.451,
          "pc2": 0.965
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0131",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.417,
          "pc2": -4.737
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0133",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.349,
          "pc2": 3.823
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.934,
          "pc2": -0.713
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.461,
          "pc2": 1.185
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.524,
          "pc2": -1.176
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -0.193,
          "pc2": -1.962
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_leviticus__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_leviticus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.052,
          "pc2": -1.416
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0001",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.035,
          "pc2": -3.974
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0010",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.226,
          "pc2": -0.627
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_deuteronomy__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.077,
          "pc2": 0.02
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_joshua__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_joshua",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.805,
          "pc2": -0.86
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_judges__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_judges",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.377,
          "pc2": -5.462
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.573,
          "pc2": 0.747
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0010",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.637,
          "pc2": -0.312
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_samuel__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.958,
          "pc2": -1.06
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_kings__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.285,
          "pc2": -2.485
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_kings__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.297,
          "pc2": -2.718
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_chronicles__c0002",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.448,
          "pc2": -6.686
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0002",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.419,
          "pc2": -3.238
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0011",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.659,
          "pc2": -4.704
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_esther__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_esther",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.441,
          "pc2": -4.821
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_job__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_job",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.207,
          "pc2": 4.023
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.563,
          "pc2": 4.984
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0017",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.429,
          "pc2": 6.552
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_proverbs__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_proverbs",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -1.87,
          "pc2": 3.746
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.276,
          "pc2": -0.12
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0014",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.256,
          "pc2": 3.096
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.97,
          "pc2": 2.069
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0015",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.134,
          "pc2": -3.109
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 7.145,
          "pc2": 2.529
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0012",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.976,
          "pc2": 0.609
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_daniel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_daniel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.002,
          "pc2": -2.38
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_zechariah__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_zechariah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.247,
          "pc2": 1.52
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_matthew__c0005",
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.916,
          "pc2": -1.576
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_mark__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_mark",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.911,
          "pc2": -0.028
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_luke__c0006",
          "doc_id": "kjv_1769__kjv__1611__new_testament_luke",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.346,
          "pc2": 4.664
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_john__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.455,
          "pc2": 5.087
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_acts__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.3,
          "pc2": -2.535
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_romans__c0001",
          "doc_id": "kjv_1769__kjv__1611__new_testament_romans",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.422,
          "pc2": 4.686
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_2_corinthians__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_corinthians",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.848,
          "pc2": 7.206
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_hebrews__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_hebrews",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.664,
          "pc2": 1.102
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_revelation__c0005",
          "doc_id": "kjv_1769__kjv__1611__new_testament_revelation",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.699,
          "pc2": -0.159
        },
        {
          "chunk_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815__c0000",
          "doc_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1815,
          "pc1": 0.127,
          "pc2": -3.263
        },
        {
          "chunk_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811__c0001",
          "doc_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1811,
          "pc1": 1.159,
          "pc2": -1.703
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0000",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.237,
          "pc2": -6.255
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0006",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.3,
          "pc2": -6.459
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0013",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": 0.076,
          "pc2": -5.604
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0019",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.151,
          "pc2": -5.363
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle__c0000",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -0.671,
          "pc2": -4.254
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle__c0002",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -0.973,
          "pc2": -2.214
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0005",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.859,
          "pc2": -0.977
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0011",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.794,
          "pc2": -2.505
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0018",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.737,
          "pc2": -2.455
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0025",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.457,
          "pc2": -0.538
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0031",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.7,
          "pc2": 0.47
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0038",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.805,
          "pc2": -1.61
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0002",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": -0.474,
          "pc2": -3.35
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0009",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": 0.12,
          "pc2": 1.167
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775__c0005",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1775,
          "pc1": -1.569,
          "pc2": -0.413
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0005",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -0.664,
          "pc2": -4.964
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0011",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.314,
          "pc2": -5.207
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0018",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.416,
          "pc2": -6.806
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0000",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -4.662,
          "pc2": 3.05
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0007",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 0.282,
          "pc2": -0.133
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0014",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.058,
          "pc2": -0.653
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0020",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.687,
          "pc2": -1.825
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0027",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.364,
          "pc2": 3.609
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0033",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.374,
          "pc2": 0.317
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0040",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.153,
          "pc2": -4.869
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0046",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.062,
          "pc2": 1.572
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0053",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 1.719,
          "pc2": 4.405
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0005",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.405,
          "pc2": 2.489
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0012",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.172,
          "pc2": 3.258
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0018",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.995,
          "pc2": 3.335
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0025",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.673,
          "pc2": 4.1
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0032",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.214,
          "pc2": 3.42
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0038",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.524,
          "pc2": 1.244
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0045",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.934,
          "pc2": 3.872
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0051",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.709,
          "pc2": 5.723
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0058",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.548,
          "pc2": 3.19
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0064",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.272,
          "pc2": 3.841
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0071",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.931,
          "pc2": 3.871
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0077",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -2.225,
          "pc2": 2.587
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0084",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -2.54,
          "pc2": 3.759
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0002",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 3.704,
          "pc2": -2.917
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0009",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 2.396,
          "pc2": -3.682
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0016",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": -3.031,
          "pc2": -3.51
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0000",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -2.299,
          "pc2": 2.662
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0001",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.521,
          "pc2": 6.704
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0002",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.553,
          "pc2": 8.451
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0000",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 0.516,
          "pc2": -0.557
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0002",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -2.873,
          "pc2": 0.042
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0004",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -3.463,
          "pc2": 4.128
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0006",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -2.327,
          "pc2": 3.011
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0008",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -1.328,
          "pc2": 5.112
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0010",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.209,
          "pc2": 6.11
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0012",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 7.899,
          "pc2": 6.042
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0014",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 7.301,
          "pc2": 7.87
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0016",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 2.935,
          "pc2": 3.885
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0018",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.708,
          "pc2": 6.575
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0020",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.746,
          "pc2": 7.422
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0022",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.616,
          "pc2": 6.899
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0025",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.072,
          "pc2": 8.327
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0027",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.482,
          "pc2": 5.255
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0029",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.687,
          "pc2": 5.266
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0031",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.565,
          "pc2": 4.661
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0033",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.206,
          "pc2": 3.636
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0035",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -0.743,
          "pc2": 2.704
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0037",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.822,
          "pc2": 4.708
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0039",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 3.746,
          "pc2": 4.351
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0041",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 2.613,
          "pc2": 4.424
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0043",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.491,
          "pc2": 5.38
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0045",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.412,
          "pc2": 3.708
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0047",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.31,
          "pc2": 4.967
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0050",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -0.902,
          "pc2": -1.731
        },
        {
          "chunk_id": "rigdon_early__pooled__c0000",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -3.325,
          "pc2": 2.586
        },
        {
          "chunk_id": "rigdon_early__pooled__c0001",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -4.758,
          "pc2": 5.239
        },
        {
          "chunk_id": "rigdon_early__pooled__c0002",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -5.348,
          "pc2": 2.236
        },
        {
          "chunk_id": "rigdon_early__pooled__c0003",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -3.717,
          "pc2": 4.436
        },
        {
          "chunk_id": "rigdon_early__pooled__c0004",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -2.051,
          "pc2": 3.939
        },
        {
          "chunk_id": "rigdon_early__pooled__c0005",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -4.449,
          "pc2": 0.413
        },
        {
          "chunk_id": "rigdon_early__pooled__c0006",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -4.805,
          "pc2": 2.112
        },
        {
          "chunk_id": "rigdon_early__pooled__c0007",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -0.704,
          "pc2": 3.231
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0000",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.139,
          "pc2": -4.397
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0001",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.744,
          "pc2": -4.805
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0002",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.283,
          "pc2": -3.981
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0003",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.899,
          "pc2": -1.615
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0004",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.437,
          "pc2": -0.14
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0005",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.592,
          "pc2": -1.27
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0006",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.158,
          "pc2": -1.651
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0007",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.211,
          "pc2": -2.563
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0008",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.304,
          "pc2": -0.022
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0009",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.747,
          "pc2": -4.127
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0010",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.638,
          "pc2": -1.904
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0011",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.007,
          "pc2": -2.912
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0012",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.04,
          "pc2": -3.966
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0013",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.147,
          "pc2": 0.303
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0014",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.933,
          "pc2": -2.804
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0015",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.211,
          "pc2": 0.19
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0016",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.449,
          "pc2": -0.331
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0017",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.809,
          "pc2": -1.398
        },
        {
          "chunk_id": "cowdery__pooled__c0000",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.168,
          "pc2": 2.554
        },
        {
          "chunk_id": "cowdery__pooled__c0001",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.12,
          "pc2": 0.687
        },
        {
          "chunk_id": "cowdery__pooled__c0002",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.009,
          "pc2": 1.748
        },
        {
          "chunk_id": "cowdery__pooled__c0003",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.558,
          "pc2": 1.408
        },
        {
          "chunk_id": "cowdery__pooled__c0004",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -1.101,
          "pc2": 0.183
        },
        {
          "chunk_id": "cowdery__pooled__c0005",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 2.35,
          "pc2": -0.497
        },
        {
          "chunk_id": "cowdery__pooled__c0006",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -0.595,
          "pc2": 0.625
        },
        {
          "chunk_id": "cowdery__pooled__c0007",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -5.157,
          "pc2": -1.002
        },
        {
          "chunk_id": "cowdery__pooled__c0008",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -5.13,
          "pc2": 0.512
        },
        {
          "chunk_id": "cowdery__pooled__c0009",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 0.45,
          "pc2": 3.14
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0000",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -4.161,
          "pc2": 0.03
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0005",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -3.866,
          "pc2": 0.77
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0011",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -5.696,
          "pc2": 2.22
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0017",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -4.138,
          "pc2": 1.376
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0003",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -0.945,
          "pc2": -1.788
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0008",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -0.689,
          "pc2": 0.354
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0014",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.547,
          "pc2": 0.882
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0020",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.472,
          "pc2": 0.33
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0026",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": 1.9,
          "pc2": 6.264
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0003",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.132,
          "pc2": -1.485
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0009",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": 1.593,
          "pc2": 4.419
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0015",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -2.673,
          "pc2": -2.51
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0021",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.818,
          "pc2": -1.989
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0026",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.769,
          "pc2": -0.596
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0032",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.967,
          "pc2": -1.423
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0038",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.189,
          "pc2": -0.37
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0044",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.847,
          "pc2": -2.064
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0049",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.341,
          "pc2": -1.709
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0055",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.212,
          "pc2": -1.045
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0061",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.535,
          "pc2": -2.965
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0067",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -6.534,
          "pc2": 0.329
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0072",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.905,
          "pc2": -0.591
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0078",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.554,
          "pc2": 1.249
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0005",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -4.694,
          "pc2": 1.287
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0011",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -2.891,
          "pc2": 1.357
        },
        {
          "chunk_id": "phelps__pooled__c0000",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -5.492,
          "pc2": 2.073
        },
        {
          "chunk_id": "phelps__pooled__c0001",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -4.014,
          "pc2": 1.593
        },
        {
          "chunk_id": "phelps__pooled__c0002",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -3.379,
          "pc2": 2.341
        },
        {
          "chunk_id": "phelps__pooled__c0003",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -1.666,
          "pc2": 1.546
        },
        {
          "chunk_id": "phelps__pooled__c0004",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -1.964,
          "pc2": 2.261
        },
        {
          "chunk_id": "phelps__pooled__c0005",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -2.149,
          "pc2": 1.906
        },
        {
          "chunk_id": "phelps__pooled__c0006",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -0.711,
          "pc2": 3.274
        },
        {
          "chunk_id": "phelps__pooled__c0007",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -2.4,
          "pc2": 0.779
        },
        {
          "chunk_id": "phelps__pooled__c0008",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -2.096,
          "pc2": 3.678
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0000",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.349,
          "pc2": -1.114
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0001",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.464,
          "pc2": -2.781
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0002",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.168,
          "pc2": -1.428
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0004",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -6.774,
          "pc2": 0.417
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0005",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.642,
          "pc2": 0.999
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0006",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.739,
          "pc2": -2.173
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0008",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -1.198,
          "pc2": -0.339
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0009",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.067,
          "pc2": -0.285
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0010",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.635,
          "pc2": 0.451
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0012",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.428,
          "pc2": -2.342
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0013",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.059,
          "pc2": -0.502
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0015",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.943,
          "pc2": -2.035
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0016",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.081,
          "pc2": -4.824
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0017",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.003,
          "pc2": -2.979
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0019",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.33,
          "pc2": -1.025
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0020",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -0.003,
          "pc2": 0.164
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0021",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": 0.343,
          "pc2": -0.696
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0023",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.015,
          "pc2": 0.667
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0024",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.841,
          "pc2": -0.438
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0026",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.696,
          "pc2": 0.239
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0000",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -7.376,
          "pc2": -0.352
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0015",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.392,
          "pc2": -1.391
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0030",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.098,
          "pc2": 1.722
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0045",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.749,
          "pc2": -1.7
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0060",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.016,
          "pc2": 4.854
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0076",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -6.102,
          "pc2": -0.829
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0004",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.408,
          "pc2": -1.764
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0019",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -5.751,
          "pc2": -0.932
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0034",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -4.887,
          "pc2": -0.097
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0050",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.045,
          "pc2": -2.6
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0065",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -4.525,
          "pc2": -1.89
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0006",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -6.72,
          "pc2": -1.167
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0021",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.531,
          "pc2": 1.988
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0037",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.954,
          "pc2": -0.49
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0052",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.821,
          "pc2": 0.988
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0067",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.103,
          "pc2": 0.623
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0082",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.146,
          "pc2": 1.353
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0098",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.735,
          "pc2": 0.844
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0113",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.215,
          "pc2": 2.864
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0128",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.168,
          "pc2": 3.336
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0143",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.193,
          "pc2": 3.19
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0159",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.99,
          "pc2": 3.708
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0174",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.913,
          "pc2": 1.679
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0010",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -4.384,
          "pc2": 3.786
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0025",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -5.125,
          "pc2": 3.159
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0004",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.328,
          "pc2": -0.318
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0019",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.419,
          "pc2": 1.404
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0034",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.026,
          "pc2": 0.05
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0049",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.267,
          "pc2": -0.571
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0065",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -4.34,
          "pc2": 1.028
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0006",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -6.554,
          "pc2": 0.244
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0021",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -3.814,
          "pc2": 3.253
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0036",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -5.804,
          "pc2": 0.86
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0010",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -4.904,
          "pc2": -1.341
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0025",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -5.655,
          "pc2": -1.013
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0040",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -6.348,
          "pc2": -1.215
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0055",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -6.808,
          "pc2": -3.205
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0010",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -4.145,
          "pc2": 0.492
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0025",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.147,
          "pc2": -0.534
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0040",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.447,
          "pc2": -1.601
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0055",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -5.899,
          "pc2": -1.856
        },
        {
          "chunk_id": "impostor__longfellow__1849__kavanagh__c0006",
          "doc_id": "impostor__longfellow__1849__kavanagh",
          "plot_group": "impostors_19c",
          "author_class": "impostor_longfellow",
          "year": 1849,
          "pc1": -6.41,
          "pc2": -1.347
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0000",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -3.653,
          "pc2": -1.153
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0015",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.852,
          "pc2": 2.736
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0030",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -6.067,
          "pc2": 0.275
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0046",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -7.44,
          "pc2": 1.482
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0061",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.862,
          "pc2": 0.588
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0076",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.481,
          "pc2": -0.071
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0091",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.945,
          "pc2": -0.728
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0107",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.212,
          "pc2": 0.757
        }
      ]
    }
  },
  "controlled": {
    "cosine_delta_without_pb": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7382,
        "phelps": 0.9781,
        "rigdon_early": 1.0117,
        "cowdery": 1.0184,
        "joseph_smith_holograph": 1.031,
        "ethan_smith": 1.0618,
        "spalding": 1.1143,
        "pratt": 1.238
      },
      "cutoff": 1.2579,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.8667,
        "phelps": 0.0667,
        "rigdon_early": 0.0417,
        "spalding": 0.0083,
        "ethan_smith": 0.0083,
        "cowdery": 0.0083
      }
    },
    "cosine_delta_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7689,
        "kjv_1769": 0.855,
        "pseudo_biblical": 0.9844,
        "phelps": 0.9997,
        "rigdon_early": 1.033,
        "cowdery": 1.0448,
        "joseph_smith_holograph": 1.0475,
        "ethan_smith": 1.1012,
        "spalding": 1.139,
        "pratt": 1.2368
      },
      "cutoff": 1.0724,
      "bom_assigned_shares": {
        "joseph_smith_dictated": 0.6667,
        "kjv_1769": 0.1417,
        "phelps": 0.125,
        "pseudo_biblical": 0.05,
        "rigdon_early": 0.0167
      }
    },
    "cosine_delta_char4_with_pb_and_kjv": {
      "mean_distance_to_bom": {
        "joseph_smith_dictated": 0.7681,
        "kjv_1769": 0.7917,
        "pseudo_biblical": 0.9309,
        "rigdon_early": 1.0004,
        "cowdery": 1.0127,
        "joseph_smith_holograph": 1.0556,
        "ethan_smith": 1.0762,
        "phelps": 1.0908,
        "spalding": 1.1689,
        "pratt": 1.2924
      },
      "cutoff": 1.1106
    },
    "general_impostors_without_pb": {
      "cowdery": {
        "mean": 0.4213,
        "median": 0.4187,
        "p90": 0.6012,
        "frac_ge_0_6": 0.125,
        "scores": [
          0.412,
          0.388,
          0.487,
          0.512,
          0.575,
          0.662,
          0.6,
          0.438,
          0.4,
          0.5,
          0.225,
          0.425,
          0.3,
          0.525,
          0.4,
          0.475,
          0.487,
          0.45,
          0.275,
          0.287,
          0.325,
          0.362,
          0.662,
          0.45,
          0.3,
          0.338,
          0.25,
          0.388,
          0.35,
          0.425,
          0.463,
          0.263,
          0.388,
          0.287,
          0.65,
          0.325,
          0.613,
          0.2,
          0.475,
          0.512
        ]
      },
      "ethan_smith": {
        "mean": 0.4147,
        "median": 0.3938,
        "p90": 0.5787,
        "frac_ge_0_6": 0.1,
        "scores": [
          0.287,
          0.412,
          0.637,
          0.3,
          0.375,
          0.725,
          0.375,
          0.613,
          0.338,
          0.475,
          0.325,
          0.575,
          0.425,
          0.45,
          0.388,
          0.412,
          0.375,
          0.575,
          0.3,
          0.562,
          0.275,
          0.463,
          0.35,
          0.662,
          0.512,
          0.45,
          0.15,
          0.375,
          0.4,
          0.237,
          0.525,
          0.35,
          0.487,
          0.175,
          0.4,
          0.362,
          0.537,
          0.225,
          0.362,
          0.362
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.7762,
        "median": 0.825,
        "p90": 0.95,
        "frac_ge_0_6": 0.8,
        "scores": [
          0.762,
          0.8,
          0.95,
          0.738,
          0.938,
          0.963,
          0.912,
          0.975,
          0.738,
          0.812,
          0.775,
          0.925,
          0.5,
          0.725,
          0.425,
          0.963,
          0.8,
          0.875,
          0.713,
          0.863,
          0.875,
          0.938,
          0.838,
          0.85,
          0.588,
          0.738,
          0.463,
          0.463,
          0.688,
          0.838,
          0.95,
          0.362,
          0.738,
          0.838,
          0.925,
          0.512,
          0.938,
          0.575,
          0.838,
          0.95
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.3678,
        "median": 0.3063,
        "p90": 0.7625,
        "frac_ge_0_6": 0.225,
        "scores": [
          0.237,
          0.2,
          0.475,
          0.225,
          0.45,
          0.775,
          0.7,
          0.762,
          0.388,
          0.35,
          0.375,
          0.688,
          0.05,
          0.287,
          0.037,
          0.787,
          0.125,
          0.237,
          0.087,
          0.4,
          0.4,
          0.725,
          0.562,
          0.163,
          0.05,
          0.275,
          0.225,
          0.025,
          0.212,
          0.3,
          0.762,
          0.0,
          0.312,
          0.525,
          0.675,
          0.212,
          0.562,
          0.087,
          0.175,
          0.825
        ]
      },
      "phelps": {
        "mean": 0.49,
        "median": 0.475,
        "p90": 0.7275,
        "frac_ge_0_6": 0.3,
        "scores": [
          0.375,
          0.5,
          0.688,
          0.425,
          0.512,
          0.887,
          0.675,
          0.662,
          0.6,
          0.5,
          0.362,
          0.588,
          0.362,
          0.475,
          0.237,
          0.725,
          0.375,
          0.463,
          0.312,
          0.438,
          0.537,
          0.55,
          0.65,
          0.75,
          0.325,
          0.475,
          0.3,
          0.25,
          0.562,
          0.312,
          0.812,
          0.15,
          0.45,
          0.287,
          0.8,
          0.325,
          0.675,
          0.163,
          0.412,
          0.65
        ]
      },
      "pratt": {
        "mean": 0.2897,
        "median": 0.2812,
        "p90": 0.375,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.25,
          0.388,
          0.55,
          0.212,
          0.263,
          0.375,
          0.275,
          0.338,
          0.163,
          0.225,
          0.25,
          0.287,
          0.25,
          0.375,
          0.263,
          0.263,
          0.138,
          0.4,
          0.175,
          0.325,
          0.338,
          0.362,
          0.25,
          0.362,
          0.338,
          0.312,
          0.25,
          0.3,
          0.3,
          0.2,
          0.275,
          0.175,
          0.263,
          0.15,
          0.375,
          0.312,
          0.362,
          0.175,
          0.362,
          0.362
        ]
      },
      "rigdon_early": {
        "mean": 0.45,
        "median": 0.4625,
        "p90": 0.6138,
        "frac_ge_0_6": 0.2,
        "scores": [
          0.237,
          0.525,
          0.562,
          0.45,
          0.388,
          0.725,
          0.662,
          0.575,
          0.25,
          0.463,
          0.475,
          0.35,
          0.325,
          0.525,
          0.525,
          0.625,
          0.362,
          0.275,
          0.3,
          0.7,
          0.6,
          0.5,
          0.5,
          0.463,
          0.263,
          0.35,
          0.613,
          0.237,
          0.6,
          0.338,
          0.45,
          0.375,
          0.375,
          0.375,
          0.613,
          0.412,
          0.487,
          0.113,
          0.463,
          0.575
        ]
      },
      "spalding": {
        "mean": 0.1963,
        "median": 0.1812,
        "p90": 0.3288,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.188,
          0.087,
          0.163,
          0.138,
          0.15,
          0.212,
          0.075,
          0.125,
          0.013,
          0.362,
          0.175,
          0.312,
          0.475,
          0.188,
          0.175,
          0.037,
          0.25,
          0.275,
          0.287,
          0.487,
          0.062,
          0.113,
          0.138,
          0.325,
          0.325,
          0.388,
          0.237,
          0.15,
          0.212,
          0.1,
          0.138,
          0.237,
          0.188,
          0.062,
          0.225,
          0.175,
          0.287,
          0.188,
          0.05,
          0.075
        ]
      }
    },
    "general_impostors_with_pb_and_kjv": {
      "cowdery": {
        "mean": 0.1794,
        "median": 0.175,
        "p90": 0.2513,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.237,
          0.175,
          0.212,
          0.2,
          0.188,
          0.212,
          0.263,
          0.25,
          0.25,
          0.225,
          0.188,
          0.138,
          0.037,
          0.263,
          0.163,
          0.1,
          0.2,
          0.163,
          0.175,
          0.188,
          0.15,
          0.113,
          0.425,
          0.175,
          0.113,
          0.113,
          0.188,
          0.175,
          0.188,
          0.113,
          0.15,
          0.138,
          0.075,
          0.05,
          0.175,
          0.188,
          0.388,
          0.1,
          0.163,
          0.175
        ]
      },
      "ethan_smith": {
        "mean": 0.1038,
        "median": 0.0938,
        "p90": 0.175,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.037,
          0.1,
          0.212,
          0.087,
          0.1,
          0.138,
          0.125,
          0.113,
          0.1,
          0.125,
          0.037,
          0.163,
          0.087,
          0.075,
          0.125,
          0.087,
          0.062,
          0.163,
          0.062,
          0.212,
          0.037,
          0.075,
          0.05,
          0.138,
          0.212,
          0.075,
          0.087,
          0.138,
          0.062,
          0.05,
          0.175,
          0.175,
          0.1,
          0.05,
          0.075,
          0.15,
          0.05,
          0.075,
          0.037,
          0.125
        ]
      },
      "joseph_smith_dictated": {
        "mean": 0.5353,
        "median": 0.5625,
        "p90": 0.7375,
        "frac_ge_0_6": 0.45,
        "scores": [
          0.463,
          0.475,
          0.738,
          0.412,
          0.85,
          0.787,
          0.713,
          0.738,
          0.662,
          0.688,
          0.65,
          0.438,
          0.237,
          0.562,
          0.188,
          0.65,
          0.562,
          0.4,
          0.438,
          0.412,
          0.613,
          0.713,
          0.588,
          0.562,
          0.4,
          0.475,
          0.237,
          0.2,
          0.487,
          0.6,
          0.75,
          0.125,
          0.562,
          0.637,
          0.7,
          0.4,
          0.65,
          0.312,
          0.613,
          0.725
        ]
      },
      "joseph_smith_holograph": {
        "mean": 0.12,
        "median": 0.0812,
        "p90": 0.3013,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.062,
          0.1,
          0.087,
          0.037,
          0.15,
          0.275,
          0.212,
          0.312,
          0.2,
          0.062,
          0.087,
          0.138,
          0.025,
          0.025,
          0.013,
          0.362,
          0.013,
          0.05,
          0.013,
          0.113,
          0.138,
          0.188,
          0.3,
          0.0,
          0.0,
          0.05,
          0.15,
          0.0,
          0.075,
          0.163,
          0.312,
          0.025,
          0.025,
          0.2,
          0.075,
          0.037,
          0.175,
          0.013,
          0.037,
          0.5
        ]
      },
      "phelps": {
        "mean": 0.2266,
        "median": 0.2125,
        "p90": 0.3888,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.15,
          0.138,
          0.175,
          0.15,
          0.35,
          0.45,
          0.263,
          0.338,
          0.463,
          0.362,
          0.163,
          0.263,
          0.1,
          0.15,
          0.05,
          0.25,
          0.175,
          0.188,
          0.15,
          0.263,
          0.1,
          0.312,
          0.388,
          0.25,
          0.212,
          0.275,
          0.188,
          0.188,
          0.362,
          0.212,
          0.4,
          0.037,
          0.225,
          0.05,
          0.212,
          0.15,
          0.25,
          0.037,
          0.163,
          0.463
        ]
      },
      "pratt": {
        "mean": 0.1025,
        "median": 0.1,
        "p90": 0.1525,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.013,
          0.1,
          0.125,
          0.175,
          0.062,
          0.138,
          0.125,
          0.1,
          0.138,
          0.113,
          0.138,
          0.05,
          0.1,
          0.087,
          0.05,
          0.15,
          0.037,
          0.125,
          0.075,
          0.188,
          0.062,
          0.113,
          0.125,
          0.062,
          0.113,
          0.1,
          0.2,
          0.062,
          0.138,
          0.075,
          0.087,
          0.087,
          0.075,
          0.062,
          0.113,
          0.062,
          0.225,
          0.025,
          0.087,
          0.138
        ]
      },
      "pseudo_biblical": {
        "mean": 0.2741,
        "median": 0.2812,
        "p90": 0.35,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.25,
          0.15,
          0.263,
          0.3,
          0.3,
          0.287,
          0.287,
          0.35,
          0.163,
          0.325,
          0.263,
          0.312,
          0.4,
          0.312,
          0.237,
          0.287,
          0.3,
          0.263,
          0.237,
          0.362,
          0.3,
          0.287,
          0.2,
          0.275,
          0.225,
          0.362,
          0.237,
          0.163,
          0.325,
          0.312,
          0.338,
          0.263,
          0.225,
          0.237,
          0.35,
          0.225,
          0.287,
          0.212,
          0.212,
          0.275
        ]
      },
      "rigdon_early": {
        "mean": 0.1638,
        "median": 0.15,
        "p90": 0.2763,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.125,
          0.125,
          0.1,
          0.15,
          0.1,
          0.188,
          0.263,
          0.163,
          0.05,
          0.175,
          0.1,
          0.075,
          0.075,
          0.125,
          0.25,
          0.225,
          0.062,
          0.05,
          0.075,
          0.4,
          0.188,
          0.188,
          0.362,
          0.062,
          0.087,
          0.113,
          0.35,
          0.1,
          0.275,
          0.237,
          0.225,
          0.225,
          0.113,
          0.225,
          0.175,
          0.15,
          0.163,
          0.062,
          0.087,
          0.287
        ]
      },
      "spalding": {
        "mean": 0.0344,
        "median": 0.025,
        "p90": 0.0875,
        "frac_ge_0_6": 0.0,
        "scores": [
          0.013,
          0.025,
          0.0,
          0.013,
          0.0,
          0.025,
          0.0,
          0.025,
          0.0,
          0.037,
          0.013,
          0.025,
          0.087,
          0.0,
          0.037,
          0.0,
          0.05,
          0.075,
          0.0,
          0.075,
          0.0,
          0.037,
          0.037,
          0.025,
          0.163,
          0.1,
          0.087,
          0.062,
          0.025,
          0.013,
          0.0,
          0.125,
          0.037,
          0.0,
          0.025,
          0.05,
          0.05,
          0.037,
          0.0,
          0.0
        ]
      },
      "kjv_1769": {
        "mean": 0.48,
        "median": 0.5062,
        "p90": 0.69,
        "frac_ge_0_6": 0.25,
        "scores": [
          0.637,
          0.287,
          0.713,
          0.375,
          0.762,
          0.725,
          0.65,
          0.588,
          0.338,
          0.438,
          0.512,
          0.625,
          0.375,
          0.512,
          0.175,
          0.338,
          0.5,
          0.475,
          0.625,
          0.25,
          0.562,
          0.512,
          0.25,
          0.5,
          0.163,
          0.438,
          0.287,
          0.25,
          0.4,
          0.575,
          0.6,
          0.312,
          0.375,
          0.537,
          0.562,
          0.487,
          0.688,
          0.537,
          0.738,
          0.525
        ]
      }
    },
    "bayesian_prior_sensitivity": [
      {
        "prior_unknown": 0.05,
        "mean_posterior": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.324,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0063,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6613
        },
        "assigned_chapter_share": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3167,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6667
        }
      },
      {
        "prior_unknown": 0.1,
        "mean_posterior": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3215,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0063,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6639
        },
        "assigned_chapter_share": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3167,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6667
        }
      },
      {
        "prior_unknown": 0.25,
        "mean_posterior": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3196,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0063,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6658
        },
        "assigned_chapter_share": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3167,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6667
        }
      },
      {
        "prior_unknown": 0.5,
        "mean_posterior": {
          "cowdery": 0.0081,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3189,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0062,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6668
        },
        "assigned_chapter_share": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3167,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6667
        }
      },
      {
        "prior_unknown": 0.75,
        "mean_posterior": {
          "cowdery": 0.0078,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3184,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0059,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6679
        },
        "assigned_chapter_share": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3167,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6667
        }
      },
      {
        "prior_unknown": 0.9,
        "mean_posterior": {
          "cowdery": 0.0069,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3177,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0051,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6703
        },
        "assigned_chapter_share": {
          "cowdery": 0.0083,
          "ethan_smith": 0.0,
          "joseph_smith_dictated": 0.3167,
          "joseph_smith_holograph": 0.0,
          "phelps": 0.0083,
          "pratt": 0.0,
          "rigdon_early": 0.0,
          "spalding": 0.0,
          "UNKNOWN": 0.6667
        }
      }
    ],
    "rare_4gram_reuse": {
      "bom_rare_4gram_types": 28831,
      "by_class": {
        "joseph_smith_dictated": {
          "words": 102000,
          "shared_rare_4grams": 3782,
          "docs": 1,
          "shared_per_10k_words": 370.784
        },
        "phelps": {
          "words": 18000,
          "shared_rare_4grams": 352,
          "docs": 1,
          "shared_per_10k_words": 195.556
        },
        "pratt": {
          "words": 277958,
          "shared_rare_4grams": 4980,
          "docs": 4,
          "shared_per_10k_words": 179.164
        },
        "cowdery": {
          "words": 20000,
          "shared_rare_4grams": 323,
          "docs": 1,
          "shared_per_10k_words": 161.5
        },
        "kjv_1769": {
          "words": 748829,
          "shared_rare_4grams": 11288,
          "docs": 55,
          "shared_per_10k_words": 150.742
        },
        "joseph_smith_holograph": {
          "words": 6000,
          "shared_rare_4grams": 63,
          "docs": 1,
          "shared_per_10k_words": 105.0
        },
        "pseudo_biblical": {
          "words": 575742,
          "shared_rare_4grams": 5491,
          "docs": 14,
          "shared_per_10k_words": 95.373
        },
        "rigdon_early": {
          "words": 15507,
          "shared_rare_4grams": 127,
          "docs": 1,
          "shared_per_10k_words": 81.898
        },
        "ethan_smith": {
          "words": 53579,
          "shared_rare_4grams": 275,
          "docs": 1,
          "shared_per_10k_words": 51.326
        },
        "spalding": {
          "words": 36000,
          "shared_rare_4grams": 150,
          "docs": 1,
          "shared_per_10k_words": 41.667
        },
        "fed_madison": {
          "words": 29463,
          "shared_rare_4grams": 71,
          "docs": 14,
          "shared_per_10k_words": 24.098
        },
        "impostor_irving": {
          "words": 251711,
          "shared_rare_4grams": 563,
          "docs": 2,
          "shared_per_10k_words": 22.367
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
          "shared_rare_4grams": 549,
          "docs": 2,
          "shared_per_10k_words": 20.383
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
          "shared_rare_4grams": 672,
          "docs": 1,
          "shared_per_10k_words": 18.771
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
        "impostor_emerson": {
          "words": 74000,
          "shared_rare_4grams": 138,
          "docs": 1,
          "shared_per_10k_words": 18.649
        },
        "bleak_house_esther": {
          "words": 202000,
          "shared_rare_4grams": 371,
          "docs": 1,
          "shared_per_10k_words": 18.366
        },
        "impostor_melville": {
          "words": 215667,
          "shared_rare_4grams": 292,
          "docs": 1,
          "shared_per_10k_words": 13.539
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
          "shared_rare_4grams": 3363,
          "shared_per_10k_words": 600.536
        },
        {
          "doc_id": "joseph_smith_dictated__pooled",
          "author_class": "joseph_smith_dictated",
          "words": 102000,
          "shared_rare_4grams": 3782,
          "shared_per_10k_words": 370.784
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "author_class": "kjv_1769",
          "words": 18000,
          "shared_rare_4grams": 503,
          "shared_per_10k_words": 279.444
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
          "shared_rare_4grams": 606,
          "shared_per_10k_words": 235.157
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "author_class": "kjv_1769",
          "words": 23695,
          "shared_rare_4grams": 556,
          "shared_per_10k_words": 234.649
        },
        {
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "author_class": "kjv_1769",
          "words": 24000,
          "shared_rare_4grams": 525,
          "shared_per_10k_words": 218.75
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
          "doc_id": "phelps__pooled",
          "author_class": "phelps",
          "words": 18000,
          "shared_rare_4grams": 352,
          "shared_per_10k_words": 195.556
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
          "shared_rare_4grams": 724,
          "shared_per_10k_words": 172.381
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "author_class": "kjv_1769",
          "words": 28000,
          "shared_rare_4grams": 474,
          "shared_per_10k_words": 169.286
        },
        {
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "author_class": "kjv_1769",
          "words": 36000,
          "shared_rare_4grams": 606,
          "shared_per_10k_words": 168.333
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
          "doc_id": "cowdery__pooled",
          "author_class": "cowdery",
          "words": 20000,
          "shared_rare_4grams": 323,
          "shared_per_10k_words": 161.5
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
        0.1099,
        0.0631
      ],
      "points": [
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0000",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.52,
          "pc2": 3.273
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0001",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.342,
          "pc2": 2.413
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0003",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.85,
          "pc2": 2.138
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0005",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.663,
          "pc2": 2.144
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0006",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.323,
          "pc2": 0.953
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0008",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.473,
          "pc2": 0.161
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0010",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.603,
          "pc2": -1.684
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0012",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.949,
          "pc2": -2.86
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0013",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.813,
          "pc2": -0.74
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0015",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.951,
          "pc2": -3.607
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0017",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.221,
          "pc2": -2.608
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0018",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.939,
          "pc2": -4.223
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0020",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.582,
          "pc2": -4.506
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0022",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.619,
          "pc2": -2.14
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0024",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.877,
          "pc2": -2.181
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0025",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.648,
          "pc2": 0.806
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0027",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.603,
          "pc2": 3.04
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0029",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.503,
          "pc2": -4.744
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0031",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.871,
          "pc2": 1.92
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0032",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.251,
          "pc2": 9.171
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0034",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.003,
          "pc2": -1.605
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0036",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.257,
          "pc2": 8.914
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0037",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.556,
          "pc2": 7.362
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0039",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.229,
          "pc2": 2.609
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0041",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.324,
          "pc2": 2.057
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0043",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.249,
          "pc2": 8.056
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0044",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.246,
          "pc2": -1.183
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0046",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.01,
          "pc2": 0.839
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0048",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.876,
          "pc2": -0.161
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0050",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.68,
          "pc2": 3.232
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0051",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.64,
          "pc2": 6.754
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0053",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.632,
          "pc2": 1.717
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0055",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.675,
          "pc2": 4.035
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0056",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.913,
          "pc2": 4.361
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0058",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.329,
          "pc2": 0.983
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0060",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.578,
          "pc2": -0.543
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0062",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.054,
          "pc2": -4.598
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0063",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.337,
          "pc2": -4.965
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0065",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 7.798,
          "pc2": -0.995
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0067",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.005,
          "pc2": -4.143
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0068",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.645,
          "pc2": 2.631
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0070",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.393,
          "pc2": 5.533
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0072",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.006,
          "pc2": 8.644
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0074",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 2.887,
          "pc2": 9.927
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0075",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.431,
          "pc2": 10.085
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0077",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.343,
          "pc2": 7.261
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0079",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.758,
          "pc2": 7.207
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0081",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.603,
          "pc2": 3.454
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0082",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.374,
          "pc2": 10.498
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0084",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.675,
          "pc2": 8.555
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0086",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.527,
          "pc2": 8.483
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0087",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 10.235,
          "pc2": -0.415
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0089",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.03,
          "pc2": 5.51
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0091",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.347,
          "pc2": -2.33
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0093",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.827,
          "pc2": 5.23
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0094",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.847,
          "pc2": 8.259
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0096",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 3.275,
          "pc2": 7.813
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0098",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.296,
          "pc2": -4.805
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0100",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 9.081,
          "pc2": -3.001
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0101",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 9.716,
          "pc2": -1.915
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0103",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 8.283,
          "pc2": -1.587
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0105",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.538,
          "pc2": 7.033
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0106",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.828,
          "pc2": 7.192
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0108",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.83,
          "pc2": -3.909
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0110",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.972,
          "pc2": -1.196
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0112",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.579,
          "pc2": 4.847
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0113",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.817,
          "pc2": 6.228
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0115",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 6.148,
          "pc2": 0.793
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0117",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 4.91,
          "pc2": -2.822
        },
        {
          "chunk_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text__c0119",
          "doc_id": "primary_bom__bom_earliest_text__1829__skousen_earliest_text",
          "plot_group": "bom_skousen_earliest",
          "author_class": "bom_skousen_earliest",
          "year": 1829,
          "pc1": 5.65,
          "pc2": -4.193
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.51,
          "pc2": 0.589
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_genesis__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_genesis",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.705,
          "pc2": -0.934
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.249,
          "pc2": 0.929
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_exodus__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_exodus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -0.323,
          "pc2": 2.162
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_leviticus__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_leviticus",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.889,
          "pc2": 1.194
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0001",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.113,
          "pc2": 4.134
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_numbers__c0010",
          "doc_id": "kjv_1769__kjv__1611__old_testament_numbers",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.149,
          "pc2": 1.06
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_deuteronomy__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.847,
          "pc2": 0.26
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_deuteronomy__c0013",
          "doc_id": "kjv_1769__kjv__1611__old_testament_deuteronomy",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.237,
          "pc2": 0.973
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_judges__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_judges",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.891,
          "pc2": 5.666
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.41,
          "pc2": -0.893
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_samuel__c0009",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.753,
          "pc2": 1.072
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_samuel__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_samuel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.572,
          "pc2": 0.209
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_kings__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.564,
          "pc2": 2.406
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_kings__c0004",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_kings",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.859,
          "pc2": 2.791
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_1_chronicles__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_1_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.524,
          "pc2": 6.805
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0002",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.039,
          "pc2": 3.187
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_2_chronicles__c0012",
          "doc_id": "kjv_1769__kjv__1611__old_testament_2_chronicles",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.675,
          "pc2": 4.672
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_esther__c0001",
          "doc_id": "kjv_1769__kjv__1611__old_testament_esther",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.071,
          "pc2": 1.365
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_job__c0007",
          "doc_id": "kjv_1769__kjv__1611__old_testament_job",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.12,
          "pc2": -3.684
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0008",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.011,
          "pc2": -3.263
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_psalms__c0017",
          "doc_id": "kjv_1769__kjv__1611__old_testament_psalms",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.363,
          "pc2": -5.984
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_proverbs__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_proverbs",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": -1.669,
          "pc2": -4.052
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0005",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.473,
          "pc2": 1.12
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_isaiah__c0014",
          "doc_id": "kjv_1769__kjv__1611__old_testament_isaiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 5.19,
          "pc2": -2.635
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0006",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.74,
          "pc2": -1.528
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_jeremiah__c0016",
          "doc_id": "kjv_1769__kjv__1611__old_testament_jeremiah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.867,
          "pc2": 0.929
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 7.202,
          "pc2": -2.188
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_ezekiel__c0013",
          "doc_id": "kjv_1769__kjv__1611__old_testament_ezekiel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 7.582,
          "pc2": -1.294
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_daniel__c0003",
          "doc_id": "kjv_1769__kjv__1611__old_testament_daniel",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.855,
          "pc2": 1.899
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__old_testament_zechariah__c0000",
          "doc_id": "kjv_1769__kjv__1611__old_testament_zechariah",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.262,
          "pc2": -1.553
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_matthew__c0006",
          "doc_id": "kjv_1769__kjv__1611__new_testament_matthew",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.829,
          "pc2": -3.225
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_mark__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_mark",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 2.827,
          "pc2": -0.013
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_luke__c0006",
          "doc_id": "kjv_1769__kjv__1611__new_testament_luke",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 3.497,
          "pc2": -5.066
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_john__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_john",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 4.877,
          "pc2": -4.958
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_acts__c0003",
          "doc_id": "kjv_1769__kjv__1611__new_testament_acts",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.971,
          "pc2": 2.174
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_romans__c0001",
          "doc_id": "kjv_1769__kjv__1611__new_testament_romans",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.921,
          "pc2": -4.997
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_2_corinthians__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_2_corinthians",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.374,
          "pc2": -6.679
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_hebrews__c0002",
          "doc_id": "kjv_1769__kjv__1611__new_testament_hebrews",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 0.91,
          "pc2": -0.869
        },
        {
          "chunk_id": "kjv_1769__kjv__1611__new_testament_revelation__c0005",
          "doc_id": "kjv_1769__kjv__1611__new_testament_revelation",
          "plot_group": "kjv_1769",
          "author_class": "kjv_1769",
          "year": 1611,
          "pc1": 1.765,
          "pc2": 0.485
        },
        {
          "chunk_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815__c0000",
          "doc_id": "pseudo_biblical__pb_chronicles_of_andrew__1815__chronicles_of_andrew_jesse_denson_1815",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1815,
          "pc1": -0.059,
          "pc2": 3.813
        },
        {
          "chunk_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811__c0001",
          "doc_id": "pseudo_biblical__pb_history_of_anti__1811__history_of_anti_christ_elias_smith_1811",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1811,
          "pc1": 0.762,
          "pc2": 0.527
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0001",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -1.435,
          "pc2": 6.826
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0007",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -1.115,
          "pc2": 6.245
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0014",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -1.421,
          "pc2": 6.237
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802__c0020",
          "doc_id": "pseudo_biblical__pb_the_american_revolution__1802__the_american_revolution_richard_snowden_1802",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1802,
          "pc1": -0.337,
          "pc2": 6.758
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle__c0001",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_1st_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -0.58,
          "pc2": 4.294
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle__c0003",
          "doc_id": "pseudo_biblical__pb_the_chronicle_of_the_king__1744__the_chronicle_of_the_kings_of_england_2nd_book_robert_dodsle",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1744,
          "pc1": -1.91,
          "pc2": 4.483
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0006",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.136,
          "pc2": 1.772
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0012",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.179,
          "pc2": 0.753
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0019",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.341,
          "pc2": 1.628
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0025",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.465,
          "pc2": 0.456
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0032",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -3.994,
          "pc2": 0.307
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785__c0038",
          "doc_id": "pseudo_biblical__pb_the_conquest_of_canaan__1785__the_conquest_of_canaan_timothy_dwight_1785",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1785,
          "pc1": -4.609,
          "pc2": 1.428
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0003",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": 0.471,
          "pc2": 5.144
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809__c0009",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_napoleo__1809__the_first_book_of_napoleon_1809",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1809,
          "pc1": 0.202,
          "pc2": -0.905
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775__c0006",
          "doc_id": "pseudo_biblical__pb_the_first_book_of_the_ame__1775__the_first_book_of_the_american_chronicles_john_leacock_1775",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1775,
          "pc1": 0.578,
          "pc2": -0.278
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0005",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -0.976,
          "pc2": 5.002
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0012",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -0.959,
          "pc2": 5.288
        },
        {
          "chunk_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816__c0018",
          "doc_id": "pseudo_biblical__pb_the_late_war__1816__the_late_war_gilbert_hunt_1816",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1816,
          "pc1": -1.476,
          "pc2": 7.449
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0001",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.907,
          "pc2": 0.717
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0007",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 0.234,
          "pc2": 0.083
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0014",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.196,
          "pc2": 0.567
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0021",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.363,
          "pc2": -1.686
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0027",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.422,
          "pc2": -4.159
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0034",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.428,
          "pc2": 1.156
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0040",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.172,
          "pc2": 4.925
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0047",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": -1.888,
          "pc2": 0.238
        },
        {
          "chunk_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806__c0053",
          "doc_id": "pseudo_biblical__pb_true_relation_of_the_holy__1806__true_relation_of_the_holy_war_1806",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1806,
          "pc1": 1.688,
          "pc2": -4.502
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0006",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 2.559,
          "pc2": -0.271
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0012",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.451,
          "pc2": -3.188
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0019",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -1.75,
          "pc2": -2.607
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0025",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 1.616,
          "pc2": -3.989
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0032",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.219,
          "pc2": -2.633
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0038",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.17,
          "pc2": -1.186
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0045",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.945,
          "pc2": -2.872
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0051",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": 0.86,
          "pc2": -5.268
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0058",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.649,
          "pc2": -2.822
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0064",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.092,
          "pc2": -3.802
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0071",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -0.764,
          "pc2": -3.409
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0077",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -1.955,
          "pc2": -2.079
        },
        {
          "chunk_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll__c0084",
          "doc_id": "pseudo_biblical__stewart_shaker__1843__holy_sacred_divine_roll",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1843,
          "pc1": -2.449,
          "pc2": -3.888
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0002",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 3.193,
          "pc2": 3.054
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0009",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": 1.714,
          "pc2": 3.681
        },
        {
          "chunk_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive__c0016",
          "doc_id": "pseudo_biblical__ilive_jasher__1751__book_of_jasher_ilive",
          "plot_group": "pseudo_biblical",
          "author_class": "pseudo_biblical",
          "year": 1751,
          "pc1": -3.744,
          "pc2": 2.298
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0000",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -2.26,
          "pc2": -2.389
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0001",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.439,
          "pc2": -6.934
        },
        {
          "chunk_id": "joseph_smith_holograph__pooled__c0002",
          "doc_id": "joseph_smith_holograph__pooled",
          "plot_group": "joseph_smith_holograph",
          "author_class": "joseph_smith_holograph",
          "year": 1835,
          "pc1": -1.365,
          "pc2": -8.535
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0000",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 0.631,
          "pc2": 0.852
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0002",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -2.68,
          "pc2": 0.308
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0004",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -3.323,
          "pc2": -4.327
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0006",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -2.111,
          "pc2": -2.718
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0008",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -1.025,
          "pc2": -4.695
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0010",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.487,
          "pc2": -5.399
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0012",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 7.607,
          "pc2": -5.247
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0014",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 7.732,
          "pc2": -7.517
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0016",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 3.041,
          "pc2": -3.661
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0018",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.886,
          "pc2": -6.126
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0020",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.702,
          "pc2": -6.746
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0022",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.542,
          "pc2": -7.033
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0025",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 6.349,
          "pc2": -8.178
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0027",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.494,
          "pc2": -4.58
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0029",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.697,
          "pc2": -4.632
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0031",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.47,
          "pc2": -4.421
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0033",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.049,
          "pc2": -2.546
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0035",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -0.429,
          "pc2": -2.035
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0037",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.134,
          "pc2": -3.976
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0039",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.098,
          "pc2": -3.89
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0041",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 2.972,
          "pc2": -3.975
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0043",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.372,
          "pc2": -4.938
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0045",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 4.573,
          "pc2": -3.191
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0047",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": 5.487,
          "pc2": -4.482
        },
        {
          "chunk_id": "joseph_smith_dictated__pooled__c0050",
          "doc_id": "joseph_smith_dictated__pooled",
          "plot_group": "joseph_smith_dictated",
          "author_class": "joseph_smith_dictated",
          "year": 1833,
          "pc1": -0.756,
          "pc2": 1.952
        },
        {
          "chunk_id": "rigdon_early__pooled__c0000",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -3.331,
          "pc2": -3.222
        },
        {
          "chunk_id": "rigdon_early__pooled__c0001",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -4.382,
          "pc2": -5.343
        },
        {
          "chunk_id": "rigdon_early__pooled__c0002",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -5.21,
          "pc2": -2.521
        },
        {
          "chunk_id": "rigdon_early__pooled__c0003",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -3.54,
          "pc2": -4.645
        },
        {
          "chunk_id": "rigdon_early__pooled__c0004",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -1.768,
          "pc2": -3.968
        },
        {
          "chunk_id": "rigdon_early__pooled__c0005",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -4.502,
          "pc2": -0.483
        },
        {
          "chunk_id": "rigdon_early__pooled__c0006",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -4.677,
          "pc2": -1.738
        },
        {
          "chunk_id": "rigdon_early__pooled__c0007",
          "doc_id": "rigdon_early__pooled",
          "plot_group": "rigdon_early",
          "author_class": "rigdon_early",
          "year": 1836,
          "pc1": -0.546,
          "pc2": -3.36
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0000",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.279,
          "pc2": 4.316
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0001",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.833,
          "pc2": 4.833
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0002",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.391,
          "pc2": 3.744
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0003",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.006,
          "pc2": 1.42
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0004",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.51,
          "pc2": -0.196
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0005",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.485,
          "pc2": 1.355
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0006",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.283,
          "pc2": 1.869
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0007",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.257,
          "pc2": 2.483
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0008",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.235,
          "pc2": 0.148
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0009",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.745,
          "pc2": 3.932
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0010",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -3.445,
          "pc2": 2.032
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0011",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.966,
          "pc2": 2.695
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0012",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.159,
          "pc2": 3.864
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0013",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.19,
          "pc2": -0.75
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0014",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -6.078,
          "pc2": 2.443
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0015",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.267,
          "pc2": -0.487
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0016",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -5.52,
          "pc2": 0.112
        },
        {
          "chunk_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia__c0017",
          "doc_id": "candidate_19c__spalding__1812__manuscript_story_oberlin_ia",
          "plot_group": "spalding",
          "author_class": "spalding",
          "year": 1812,
          "pc1": -4.787,
          "pc2": 1.422
        },
        {
          "chunk_id": "cowdery__pooled__c0000",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.049,
          "pc2": -2.446
        },
        {
          "chunk_id": "cowdery__pooled__c0001",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.079,
          "pc2": -1.11
        },
        {
          "chunk_id": "cowdery__pooled__c0002",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.909,
          "pc2": -1.981
        },
        {
          "chunk_id": "cowdery__pooled__c0003",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -3.752,
          "pc2": -1.659
        },
        {
          "chunk_id": "cowdery__pooled__c0004",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -0.85,
          "pc2": 0.064
        },
        {
          "chunk_id": "cowdery__pooled__c0005",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 2.235,
          "pc2": 1.013
        },
        {
          "chunk_id": "cowdery__pooled__c0006",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -0.756,
          "pc2": -0.65
        },
        {
          "chunk_id": "cowdery__pooled__c0007",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -5.166,
          "pc2": 0.617
        },
        {
          "chunk_id": "cowdery__pooled__c0008",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": -4.973,
          "pc2": -0.572
        },
        {
          "chunk_id": "cowdery__pooled__c0009",
          "doc_id": "cowdery__pooled",
          "plot_group": "cowdery",
          "author_class": "cowdery",
          "year": 1835,
          "pc1": 0.483,
          "pc2": -2.958
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0000",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -4.138,
          "pc2": -0.178
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0005",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -3.775,
          "pc2": -0.52
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0011",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -5.488,
          "pc2": -2.356
        },
        {
          "chunk_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology__c0017",
          "doc_id": "candidate_19c__pratt__1855__key_to_the_science_of_theology",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1855,
          "pc1": -3.919,
          "pc2": -1.691
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0003",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -0.664,
          "pc2": 2.123
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0008",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -0.491,
          "pc2": 0.102
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0014",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.489,
          "pc2": -0.714
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0020",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": -1.552,
          "pc2": -0.319
        },
        {
          "chunk_id": "candidate_19c__pratt__1837__voice_of_warning__c0026",
          "doc_id": "candidate_19c__pratt__1837__voice_of_warning",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1837,
          "pc1": 2.276,
          "pc2": -5.974
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0003",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.968,
          "pc2": 1.401
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0009",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": 1.646,
          "pc2": -4.479
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0015",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -2.824,
          "pc2": 2.442
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0021",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.786,
          "pc2": 2.202
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0026",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.905,
          "pc2": 0.532
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0032",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.072,
          "pc2": 1.336
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0038",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.142,
          "pc2": 0.487
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0044",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.79,
          "pc2": 1.907
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0049",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -4.266,
          "pc2": 1.832
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0055",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.146,
          "pc2": 1.223
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0061",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -5.51,
          "pc2": 3.006
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0067",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -6.598,
          "pc2": -0.531
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0072",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.702,
          "pc2": 0.581
        },
        {
          "chunk_id": "candidate_19c__pratt__1874__autobiography_ppp__c0078",
          "doc_id": "candidate_19c__pratt__1874__autobiography_ppp",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1874,
          "pc1": -3.47,
          "pc2": -1.289
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0005",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -4.464,
          "pc2": -1.315
        },
        {
          "chunk_id": "candidate_19c__pratt__1840__millennium_and_treatise__c0011",
          "doc_id": "candidate_19c__pratt__1840__millennium_and_treatise",
          "plot_group": "pratt",
          "author_class": "pratt",
          "year": 1840,
          "pc1": -2.805,
          "pc2": -1.074
        },
        {
          "chunk_id": "phelps__pooled__c0000",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -5.458,
          "pc2": -2.591
        },
        {
          "chunk_id": "phelps__pooled__c0001",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -3.947,
          "pc2": -1.645
        },
        {
          "chunk_id": "phelps__pooled__c0002",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -3.071,
          "pc2": -2.293
        },
        {
          "chunk_id": "phelps__pooled__c0003",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -1.547,
          "pc2": -1.297
        },
        {
          "chunk_id": "phelps__pooled__c0004",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -2.005,
          "pc2": -2.572
        },
        {
          "chunk_id": "phelps__pooled__c0005",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -1.845,
          "pc2": -1.776
        },
        {
          "chunk_id": "phelps__pooled__c0006",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -0.477,
          "pc2": -3.178
        },
        {
          "chunk_id": "phelps__pooled__c0007",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -2.538,
          "pc2": -1.224
        },
        {
          "chunk_id": "phelps__pooled__c0008",
          "doc_id": "phelps__pooled",
          "plot_group": "phelps",
          "author_class": "phelps",
          "year": 1835,
          "pc1": -1.984,
          "pc2": -3.916
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0000",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.063,
          "pc2": 1.106
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0001",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.504,
          "pc2": 2.561
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0002",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.219,
          "pc2": 1.277
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0004",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -6.563,
          "pc2": -0.817
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0005",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.385,
          "pc2": -0.59
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0006",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -5.558,
          "pc2": 2.08
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0008",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -1.04,
          "pc2": 0.429
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0009",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -2.046,
          "pc2": 0.37
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0010",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.469,
          "pc2": -0.322
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0012",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.159,
          "pc2": 2.274
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0013",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.959,
          "pc2": 0.24
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0015",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.893,
          "pc2": 2.227
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0016",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.34,
          "pc2": 4.967
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0017",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.078,
          "pc2": 3.045
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0019",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -3.201,
          "pc2": 1.032
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0020",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -0.131,
          "pc2": 0.053
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0021",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": 0.298,
          "pc2": 0.909
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0023",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.486,
          "pc2": -0.499
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0024",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.515,
          "pc2": 0.399
        },
        {
          "chunk_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823__c0026",
          "doc_id": "candidate_19c__ethan_smith__1823__view_of_the_hebrews_1823",
          "plot_group": "ethan_smith",
          "author_class": "ethan_smith",
          "year": 1823,
          "pc1": -4.814,
          "pc2": -0.577
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0000",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -7.519,
          "pc2": -0.1
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0015",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.45,
          "pc2": 0.718
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0030",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -4.988,
          "pc2": -2.26
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0045",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -5.812,
          "pc2": 1.131
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0060",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -4.693,
          "pc2": -5.177
        },
        {
          "chunk_id": "impostor__cooper__1823__the_pioneers__c0076",
          "doc_id": "impostor__cooper__1823__the_pioneers",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1823,
          "pc1": -6.016,
          "pc2": 0.231
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0004",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.37,
          "pc2": 1.669
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0019",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -5.803,
          "pc2": 0.531
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0034",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -4.838,
          "pc2": -0.215
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0050",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -6.143,
          "pc2": 2.307
        },
        {
          "chunk_id": "impostor__cooper__1826__last_of_the_mohicans__c0065",
          "doc_id": "impostor__cooper__1826__last_of_the_mohicans",
          "plot_group": "impostors_19c",
          "author_class": "impostor_cooper",
          "year": 1826,
          "pc1": -4.589,
          "pc2": 1.694
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0006",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -7.052,
          "pc2": 0.054
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0021",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.759,
          "pc2": -2.689
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0037",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.896,
          "pc2": -0.328
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0052",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.79,
          "pc2": -1.672
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0067",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.321,
          "pc2": -1.516
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0082",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.326,
          "pc2": -1.907
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0098",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.852,
          "pc2": -1.718
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0113",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.371,
          "pc2": -3.827
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0128",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.205,
          "pc2": -3.936
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0143",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -5.403,
          "pc2": -4.501
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0159",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -3.878,
          "pc2": -4.466
        },
        {
          "chunk_id": "impostor__dickens__1850__david_copperfield__c0174",
          "doc_id": "impostor__dickens__1850__david_copperfield",
          "plot_group": "impostors_19c",
          "author_class": "impostor_dickens",
          "year": 1850,
          "pc1": -4.886,
          "pc2": -2.269
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0010",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -4.245,
          "pc2": -3.889
        },
        {
          "chunk_id": "impostor__emerson__1841__essays_first_series__c0025",
          "doc_id": "impostor__emerson__1841__essays_first_series",
          "plot_group": "impostors_19c",
          "author_class": "impostor_emerson",
          "year": 1841,
          "pc1": -5.253,
          "pc2": -3.944
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0004",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.603,
          "pc2": -0.163
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0019",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.412,
          "pc2": -1.868
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0034",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -6.143,
          "pc2": -0.571
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0049",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -5.246,
          "pc2": -0.055
        },
        {
          "chunk_id": "impostor__hawthorne__1837__twice_told_tales__c0065",
          "doc_id": "impostor__hawthorne__1837__twice_told_tales",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1837,
          "pc1": -4.421,
          "pc2": -1.228
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0006",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -6.54,
          "pc2": -1.111
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0021",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -3.725,
          "pc2": -3.577
        },
        {
          "chunk_id": "impostor__hawthorne__1850__scarlet_letter__c0036",
          "doc_id": "impostor__hawthorne__1850__scarlet_letter",
          "plot_group": "impostors_19c",
          "author_class": "impostor_hawthorne",
          "year": 1850,
          "pc1": -5.986,
          "pc2": -1.715
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0010",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -4.929,
          "pc2": 1.258
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0025",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -5.417,
          "pc2": 0.904
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0040",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -6.207,
          "pc2": 0.698
        },
        {
          "chunk_id": "impostor__irving__1809__history_of_new_york__c0055",
          "doc_id": "impostor__irving__1809__history_of_new_york",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1809,
          "pc1": -6.705,
          "pc2": 2.85
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0010",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -4.234,
          "pc2": -0.886
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0025",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.261,
          "pc2": -0.095
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0040",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.208,
          "pc2": 1.194
        },
        {
          "chunk_id": "impostor__irving__1819__sketch_book__c0055",
          "doc_id": "impostor__irving__1819__sketch_book",
          "plot_group": "impostors_19c",
          "author_class": "impostor_irving",
          "year": 1819,
          "pc1": -6.266,
          "pc2": 1.013
        },
        {
          "chunk_id": "impostor__longfellow__1849__kavanagh__c0006",
          "doc_id": "impostor__longfellow__1849__kavanagh",
          "plot_group": "impostors_19c",
          "author_class": "impostor_longfellow",
          "year": 1849,
          "pc1": -6.285,
          "pc2": 0.902
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0000",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -3.596,
          "pc2": 0.927
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0015",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.727,
          "pc2": -3.001
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0030",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.871,
          "pc2": -0.851
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0046",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -7.366,
          "pc2": -2.054
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0061",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.163,
          "pc2": -1.406
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0076",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -5.524,
          "pc2": -0.506
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0091",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.946,
          "pc2": 0.373
        },
        {
          "chunk_id": "impostor__melville__1851__moby_dick__c0107",
          "doc_id": "impostor__melville__1851__moby_dick",
          "plot_group": "impostors_19c",
          "author_class": "impostor_melville",
          "year": 1851,
          "pc1": -4.103,
          "pc2": -0.891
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
