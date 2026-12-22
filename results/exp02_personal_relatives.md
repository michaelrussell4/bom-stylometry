# Experiment 2: Personal Relative Pronouns (Carmack 2021 Chi-Square Benchmark)

## 1. Exact Dataset & Preprocessing State
```json
{
  "primary_bom": "Skousen Earliest Text (Pipeline A raw & Pipeline B KJV+formula masked)",
  "sensitivity_bom": "1830 First Edition (Pipeline A & B)",
  "rule_zero_punct": "Strictly zero-punctuation token-pattern extraction (head noun at i-1)",
  "lexicons": "Both broad personal antecedents & strict human-only antecedents evaluated"
}
```

## 2. Control-Group Sanity Check
```json
{
  "expected_diachronic_direction": "Personal 'which' should be highest in 1500-1650 EEBO & 1769 KJV and sharply lower in 1750-1850 prose.",
  "tcp_1500_1549_which_pct": 7.73,
  "tcp_1600_1649_which_pct": 11.32,
  "tcp_1750_1799_which_pct": 7.37,
  "kjv_1769_which_pct": 18.72,
  "impostors_19c_which_pct": 4.08,
  "audit_examples_saved": 97
}
```

## 3. Primary Results
```json
{
  "broad_antecedents": {
    "bleak_house_esther": {
      "words": 202075,
      "who_whom_whose": 125,
      "which": 14,
      "that": 72,
      "total": 211,
      "who_pct": 59.24,
      "which_pct": 6.64,
      "that_pct": 34.12,
      "vs_bom_ctrl": {
        "chi2": 252.49,
        "p": 1.4866059440862117e-55,
        "cramers_v": 0.3661
      }
    },
    "bleak_house_omniscient": {
      "words": 152717,
      "who_whom_whose": 89,
      "which": 10,
      "that": 33,
      "total": 132,
      "who_pct": 67.42,
      "which_pct": 7.58,
      "that_pct": 25.0,
      "vs_bom_ctrl": {
        "chi2": 227.2,
        "p": 4.619449418461562e-50,
        "cramers_v": 0.3548
      }
    },
    "bom_1830_ctrl": {
      "words": 239294,
      "who_whom_whose": 248,
      "which": 711,
      "that": 702,
      "total": 1661,
      "who_pct": 14.93,
      "which_pct": 42.81,
      "that_pct": 42.26,
      "vs_bom_ctrl": {
        "chi2": 0.04,
        "p": 0.9786024894033659,
        "cramers_v": 0.0036
      }
    },
    "bom_1830_raw": {
      "words": 268317,
      "who_whom_whose": 257,
      "which": 754,
      "that": 749,
      "total": 1760,
      "who_pct": 14.6,
      "which_pct": 42.84,
      "that_pct": 42.56,
      "vs_bom_ctrl": {
        "chi2": 0.14,
        "p": 0.9333458434897473,
        "cramers_v": 0.0063
      }
    },
    "bom_earliest_ctrl": {
      "words": 240223,
      "who_whom_whose": 249,
      "which": 722,
      "that": 702,
      "total": 1673,
      "who_pct": 14.88,
      "which_pct": 43.16,
      "that_pct": 41.96,
      "vs_bom_ctrl": null
    },
    "bom_earliest_raw": {
      "words": 269228,
      "who_whom_whose": 259,
      "which": 763,
      "that": 749,
      "total": 1771,
      "who_pct": 14.62,
      "which_pct": 43.08,
      "that_pct": 42.29,
      "vs_bom_ctrl": {
        "chi2": 0.06,
        "p": 0.9691517602483578,
        "cramers_v": 0.0043
      }
    },
    "control_federalist_1788": {
      "words": 192302,
      "who_whom_whose": 281,
      "which": 59,
      "that": 16,
      "total": 356,
      "who_pct": 78.93,
      "which_pct": 16.57,
      "that_pct": 4.49,
      "vs_bom_ctrl": {
        "chi2": 631.32,
        "p": 8.12267824992073e-138,
        "cramers_v": 0.5578
      }
    },
    "cowdery": {
      "words": 21093,
      "who_whom_whose": 69,
      "which": 8,
      "that": 9,
      "total": 86,
      "who_pct": 80.23,
      "which_pct": 9.3,
      "that_pct": 10.47,
      "vs_bom_ctrl": {
        "chi2": 235.88,
        "p": 6.018268395903873e-52,
        "cramers_v": 0.3662
      }
    },
    "ethan_smith": {
      "words": 53579,
      "who_whom_whose": 73,
      "which": 9,
      "that": 23,
      "total": 105,
      "who_pct": 69.52,
      "which_pct": 8.57,
      "that_pct": 21.9,
      "vs_bom_ctrl": {
        "chi2": 201.36,
        "p": 1.8800780548823656e-44,
        "cramers_v": 0.3365
      }
    },
    "impostors_19c_prose": {
      "words": 1503327,
      "who_whom_whose": 1275,
      "which": 73,
      "that": 440,
      "total": 1788,
      "who_pct": 71.31,
      "which_pct": 4.08,
      "that_pct": 24.61,
      "vs_bom_ctrl": {
        "chi2": 1278.24,
        "p": 2.7098156304594e-278,
        "cramers_v": 0.6077
      }
    },
    "joseph_smith_dictated": {
      "words": 102225,
      "who_whom_whose": 391,
      "which": 40,
      "that": 156,
      "total": 587,
      "who_pct": 66.61,
      "which_pct": 6.81,
      "that_pct": 26.58,
      "vs_bom_ctrl": {
        "chi2": 607.87,
        "p": 1.0086225936014422e-132,
        "cramers_v": 0.5186
      }
    },
    "joseph_smith_holograph": {
      "words": 6761,
      "who_whom_whose": 16,
      "which": 1,
      "that": 6,
      "total": 23,
      "who_pct": 69.57,
      "which_pct": 4.35,
      "that_pct": 26.09,
      "vs_bom_ctrl": {
        "chi2": 52.8,
        "p": 3.4208070986785913e-12,
        "cramers_v": 0.1764
      }
    },
    "kjv_1769": {
      "words": 791597,
      "who_whom_whose": 563,
      "which": 686,
      "that": 2415,
      "total": 3664,
      "who_pct": 15.37,
      "which_pct": 18.72,
      "that_pct": 65.91,
      "vs_bom_ctrl": {
        "chi2": 372.89,
        "p": 1.064629861085723e-81,
        "cramers_v": 0.2643
      }
    },
    "phelps": {
      "words": 18602,
      "who_whom_whose": 15,
      "which": 1,
      "that": 30,
      "total": 46,
      "who_pct": 32.61,
      "which_pct": 2.17,
      "that_pct": 65.22,
      "vs_bom_ctrl": {
        "chi2": 32.72,
        "p": 7.841180246427357e-08,
        "cramers_v": 0.138
      }
    },
    "pratt": {
      "words": 278786,
      "who_whom_whose": 487,
      "which": 53,
      "that": 142,
      "total": 682,
      "who_pct": 71.41,
      "which_pct": 7.77,
      "that_pct": 20.82,
      "vs_bom_ctrl": {
        "chi2": 740.05,
        "p": 1.994523692839888e-161,
        "cramers_v": 0.5606
      }
    },
    "pseudo_biblical_all": {
      "words": 591860,
      "who_whom_whose": 1113,
      "which": 121,
      "that": 609,
      "total": 1843,
      "who_pct": 60.39,
      "which_pct": 6.57,
      "that_pct": 33.04,
      "vs_bom_ctrl": {
        "chi2": 977.22,
        "p": 6.296572075456459e-213,
        "cramers_v": 0.5272
      }
    },
    "rigdon_early": {
      "words": 15480,
      "who_whom_whose": 57,
      "which": 3,
      "that": 21,
      "total": 81,
      "who_pct": 70.37,
      "which_pct": 3.7,
      "that_pct": 25.93,
      "vs_bom_ctrl": {
        "chi2": 170.26,
        "p": 1.0691837381631682e-37,
        "cramers_v": 0.3116
      }
    },
    "spalding": {
      "words": 36472,
      "who_whom_whose": 56,
      "which": 2,
      "that": 7,
      "total": 65,
      "who_pct": 86.15,
      "which_pct": 3.08,
      "that_pct": 10.77,
      "vs_bom_ctrl": {
        "chi2": 220.15,
        "p": 1.5643541069065283e-48,
        "cramers_v": 0.3559
      }
    },
    "tcp_1500_1549": {
      "words": 1267291,
      "who_whom_whose": 178,
      "which": 105,
      "that": 1076,
      "total": 1359,
      "who_pct": 13.1,
      "which_pct": 7.73,
      "that_pct": 79.18,
      "vs_bom_ctrl": {
        "chi2": 523.9,
        "p": 1.7225997946392335e-114,
        "cramers_v": 0.4157
      }
    },
    "tcp_1550_1599": {
      "words": 1406918,
      "who_whom_whose": 592,
      "which": 481,
      "that": 1298,
      "total": 2371,
      "who_pct": 24.97,
      "which_pct": 20.29,
      "that_pct": 54.74,
      "vs_bom_ctrl": {
        "chi2": 252.84,
        "p": 1.2510001809613251e-55,
        "cramers_v": 0.25
      }
    },
    "tcp_1600_1649": {
      "words": 1851755,
      "who_whom_whose": 1533,
      "which": 473,
      "that": 2174,
      "total": 4180,
      "who_pct": 36.67,
      "which_pct": 11.32,
      "that_pct": 52.01,
      "vs_bom_ctrl": {
        "chi2": 804.18,
        "p": 2.3702557719382093e-175,
        "cramers_v": 0.3707
      }
    },
    "tcp_1650_1699": {
      "words": 1226126,
      "who_whom_whose": 1485,
      "which": 453,
      "that": 2096,
      "total": 4034,
      "who_pct": 36.81,
      "which_pct": 11.23,
      "that_pct": 51.96,
      "vs_bom_ctrl": {
        "chi2": 796.72,
        "p": 9.850006165431146e-174,
        "cramers_v": 0.3736
      }
    },
    "tcp_1700_1749": {
      "words": 771966,
      "who_whom_whose": 934,
      "which": 173,
      "that": 983,
      "total": 2090,
      "who_pct": 44.69,
      "which_pct": 8.28,
      "that_pct": 47.03,
      "vs_bom_ctrl": {
        "chi2": 743.18,
        "p": 4.1776896003940494e-162,
        "cramers_v": 0.4444
      }
    },
    "tcp_1750_1799": {
      "words": 666298,
      "who_whom_whose": 807,
      "which": 91,
      "that": 336,
      "total": 1234,
      "who_pct": 65.4,
      "which_pct": 7.37,
      "that_pct": 27.23,
      "vs_bom_ctrl": {
        "chi2": 867.13,
        "p": 5.078926392521212e-189,
        "cramers_v": 0.5462
      }
    },
    "twain_archaic_pastiche": {
      "words": 71266,
      "who_whom_whose": 54,
      "which": 2,
      "that": 32,
      "total": 88,
      "who_pct": 61.36,
      "which_pct": 2.27,
      "that_pct": 36.36,
      "vs_bom_ctrl": {
        "chi2": 139.59,
        "p": 4.883906056834611e-31,
        "cramers_v": 0.2815
      }
    },
    "twain_modern": {
      "words": 269345,
      "who_whom_whose": 149,
      "which": 12,
      "that": 64,
      "total": 225,
      "who_pct": 66.22,
      "which_pct": 5.33,
      "that_pct": 28.44,
      "vs_bom_ctrl": {
        "chi2": 331.62,
        "p": 9.756583141245149e-73,
        "cramers_v": 0.418
      }
    }
  },
  "strict_antecedents": {
    "bleak_house_esther": {
      "words": 202075,
      "who_whom_whose": 84,
      "which": 13,
      "that": 48,
      "total": 145,
      "who_pct": 57.93,
      "which_pct": 8.97,
      "that_pct": 33.1,
      "vs_bom_ctrl": {
        "chi2": 171.57,
        "p": 5.553987901563882e-38,
        "cramers_v": 0.3758
      }
    },
    "bleak_house_omniscient": {
      "words": 152717,
      "who_whom_whose": 58,
      "which": 7,
      "that": 23,
      "total": 88,
      "who_pct": 65.91,
      "which_pct": 7.95,
      "that_pct": 26.14,
      "vs_bom_ctrl": {
        "chi2": 156.55,
        "p": 1.0130090521641697e-34,
        "cramers_v": 0.3677
      }
    },
    "bom_1830_ctrl": {
      "words": 239294,
      "who_whom_whose": 146,
      "which": 404,
      "that": 509,
      "total": 1059,
      "who_pct": 13.79,
      "which_pct": 38.15,
      "that_pct": 48.06,
      "vs_bom_ctrl": {
        "chi2": 0.1,
        "p": 0.9534544378184502,
        "cramers_v": 0.0067
      }
    },
    "bom_1830_raw": {
      "words": 268317,
      "who_whom_whose": 155,
      "which": 430,
      "that": 543,
      "total": 1128,
      "who_pct": 13.74,
      "which_pct": 38.12,
      "that_pct": 48.14,
      "vs_bom_ctrl": {
        "chi2": 0.1,
        "p": 0.9496216438234876,
        "cramers_v": 0.0069
      }
    },
    "bom_earliest_ctrl": {
      "words": 240223,
      "who_whom_whose": 145,
      "which": 415,
      "that": 510,
      "total": 1070,
      "who_pct": 13.55,
      "which_pct": 38.79,
      "that_pct": 47.66,
      "vs_bom_ctrl": null
    },
    "bom_earliest_raw": {
      "words": 269228,
      "who_whom_whose": 155,
      "which": 440,
      "that": 544,
      "total": 1139,
      "who_pct": 13.61,
      "which_pct": 38.63,
      "that_pct": 47.76,
      "vs_bom_ctrl": {
        "chi2": 0.01,
        "p": 0.9970875040910107,
        "cramers_v": 0.0016
      }
    },
    "control_federalist_1788": {
      "words": 192302,
      "who_whom_whose": 112,
      "which": 10,
      "that": 4,
      "total": 126,
      "who_pct": 88.89,
      "which_pct": 7.94,
      "that_pct": 3.17,
      "vs_bom_ctrl": {
        "chi2": 379.85,
        "p": 3.289535881405317e-83,
        "cramers_v": 0.5636
      }
    },
    "cowdery": {
      "words": 21093,
      "who_whom_whose": 27,
      "which": 4,
      "that": 7,
      "total": 38,
      "who_pct": 71.05,
      "which_pct": 10.53,
      "that_pct": 18.42,
      "vs_bom_ctrl": {
        "chi2": 92.64,
        "p": 7.662120683841742e-21,
        "cramers_v": 0.2891
      }
    },
    "ethan_smith": {
      "words": 53579,
      "who_whom_whose": 27,
      "which": 3,
      "that": 15,
      "total": 45,
      "who_pct": 60.0,
      "which_pct": 6.67,
      "that_pct": 33.33,
      "vs_bom_ctrl": {
        "chi2": 74.16,
        "p": 7.864747102885441e-17,
        "cramers_v": 0.2579
      }
    },
    "impostors_19c_prose": {
      "words": 1503327,
      "who_whom_whose": 743,
      "which": 29,
      "that": 216,
      "total": 988,
      "who_pct": 75.2,
      "which_pct": 2.94,
      "that_pct": 21.86,
      "vs_bom_ctrl": {
        "chi2": 855.43,
        "p": 1.7587420884895052e-186,
        "cramers_v": 0.6447
      }
    },
    "joseph_smith_dictated": {
      "words": 102225,
      "who_whom_whose": 245,
      "which": 29,
      "that": 123,
      "total": 397,
      "who_pct": 61.71,
      "which_pct": 7.3,
      "that_pct": 30.98,
      "vs_bom_ctrl": {
        "chi2": 366.13,
        "p": 3.1319901315328695e-80,
        "cramers_v": 0.4996
      }
    },
    "joseph_smith_holograph": {
      "words": 6761,
      "who_whom_whose": 14,
      "which": 1,
      "that": 1,
      "total": 16,
      "who_pct": 87.5,
      "which_pct": 6.25,
      "that_pct": 6.25,
      "vs_bom_ctrl": {
        "chi2": 68.98,
        "p": 1.0488777636699133e-15,
        "cramers_v": 0.252
      }
    },
    "kjv_1769": {
      "words": 791597,
      "who_whom_whose": 477,
      "which": 536,
      "that": 1576,
      "total": 2589,
      "who_pct": 18.42,
      "which_pct": 20.7,
      "that_pct": 60.87,
      "vs_bom_ctrl": {
        "chi2": 128.99,
        "p": 9.779031335677642e-29,
        "cramers_v": 0.1878
      }
    },
    "phelps": {
      "words": 18602,
      "who_whom_whose": 8,
      "which": 0,
      "that": 19,
      "total": 27,
      "who_pct": 29.63,
      "which_pct": 0.0,
      "that_pct": 70.37,
      "vs_bom_ctrl": {
        "chi2": 18.17,
        "p": 0.0001134075180645991,
        "cramers_v": 0.1287
      }
    },
    "pratt": {
      "words": 278786,
      "who_whom_whose": 269,
      "which": 33,
      "that": 99,
      "total": 401,
      "who_pct": 67.08,
      "which_pct": 8.23,
      "that_pct": 24.69,
      "vs_bom_ctrl": {
        "chi2": 423.6,
        "p": 1.0403290421759283e-92,
        "cramers_v": 0.5366
      }
    },
    "pseudo_biblical_all": {
      "words": 591860,
      "who_whom_whose": 585,
      "which": 103,
      "that": 359,
      "total": 1047,
      "who_pct": 55.87,
      "which_pct": 9.84,
      "that_pct": 34.29,
      "vs_bom_ctrl": {
        "chi2": 479.17,
        "p": 8.889437804536851e-105,
        "cramers_v": 0.4758
      }
    },
    "rigdon_early": {
      "words": 15480,
      "who_whom_whose": 24,
      "which": 1,
      "that": 11,
      "total": 36,
      "who_pct": 66.67,
      "which_pct": 2.78,
      "that_pct": 30.56,
      "vs_bom_ctrl": {
        "chi2": 78.47,
        "p": 9.114643811264231e-18,
        "cramers_v": 0.2664
      }
    },
    "spalding": {
      "words": 36472,
      "who_whom_whose": 31,
      "which": 1,
      "that": 4,
      "total": 36,
      "who_pct": 86.11,
      "which_pct": 2.78,
      "that_pct": 11.11,
      "vs_bom_ctrl": {
        "chi2": 137.25,
        "p": 1.5739866386791189e-30,
        "cramers_v": 0.3523
      }
    },
    "tcp_1500_1549": {
      "words": 1267291,
      "who_whom_whose": 158,
      "which": 92,
      "that": 790,
      "total": 1040,
      "who_pct": 15.19,
      "which_pct": 8.85,
      "that_pct": 75.96,
      "vs_bom_ctrl": {
        "chi2": 266.27,
        "p": 1.5143826619080554e-58,
        "cramers_v": 0.3552
      }
    },
    "tcp_1550_1599": {
      "words": 1406918,
      "who_whom_whose": 454,
      "which": 333,
      "that": 908,
      "total": 1695,
      "who_pct": 26.78,
      "which_pct": 19.65,
      "that_pct": 53.57,
      "vs_bom_ctrl": {
        "chi2": 146.3,
        "p": 1.7039167394671719e-32,
        "cramers_v": 0.23
      }
    },
    "tcp_1600_1649": {
      "words": 1851755,
      "who_whom_whose": 1180,
      "which": 327,
      "that": 1450,
      "total": 2957,
      "who_pct": 39.91,
      "which_pct": 11.06,
      "that_pct": 49.04,
      "vs_bom_ctrl": {
        "chi2": 493.96,
        "p": 5.463832585423243e-108,
        "cramers_v": 0.3502
      }
    },
    "tcp_1650_1699": {
      "words": 1226126,
      "who_whom_whose": 959,
      "which": 310,
      "that": 1258,
      "total": 2527,
      "who_pct": 37.95,
      "which_pct": 12.27,
      "that_pct": 49.78,
      "vs_bom_ctrl": {
        "chi2": 408.74,
        "p": 1.7536802449833952e-89,
        "cramers_v": 0.3371
      }
    },
    "tcp_1700_1749": {
      "words": 771966,
      "who_whom_whose": 576,
      "which": 120,
      "that": 651,
      "total": 1347,
      "who_pct": 42.76,
      "which_pct": 8.91,
      "that_pct": 48.33,
      "vs_bom_ctrl": {
        "chi2": 411.08,
        "p": 5.420652743540541e-90,
        "cramers_v": 0.4124
      }
    },
    "tcp_1750_1799": {
      "words": 666298,
      "who_whom_whose": 366,
      "which": 41,
      "that": 174,
      "total": 581,
      "who_pct": 62.99,
      "which_pct": 7.06,
      "that_pct": 29.95,
      "vs_bom_ctrl": {
        "chi2": 463.18,
        "p": 2.6467076195848696e-101,
        "cramers_v": 0.5297
      }
    },
    "twain_archaic_pastiche": {
      "words": 71266,
      "who_whom_whose": 36,
      "which": 2,
      "that": 21,
      "total": 59,
      "who_pct": 61.02,
      "which_pct": 3.39,
      "that_pct": 35.59,
      "vs_bom_ctrl": {
        "chi2": 99.28,
        "p": 2.765787184330967e-22,
        "cramers_v": 0.2965
      }
    },
    "twain_modern": {
      "words": 269345,
      "who_whom_whose": 92,
      "which": 3,
      "that": 31,
      "total": 126,
      "who_pct": 73.02,
      "which_pct": 2.38,
      "that_pct": 24.6,
      "vs_bom_ctrl": {
        "chi2": 257.15,
        "p": 1.4495110695472077e-56,
        "cramers_v": 0.4637
      }
    }
  }
}
```

## 4. Falsification & Confounders
- Zero-punctuation lexical pattern matching at position (i-1) misses intervening modifiers/prepositional phrases and can occasionally misclassify non-restrictive or complementizer 'that' — mitigated via strict antecedent sensitivity check and 100-row auditable example sample.
- High personal 'which' in the Book of Mormon could reflect authentic Early Modern English syntax, deliberate KJV/biblical imitation beyond our pseudo-biblical controls, or dialectal retention.
- Comparing Skousen's Earliest Text vs. 1830 First Edition shows whether Joseph Smith / Oliver Cowdery / John Gilbert edited personal 'which' toward 'who' in 1830.
