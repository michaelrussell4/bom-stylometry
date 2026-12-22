# Experiment 3: Mosiah-Priority Chronological Lexical Drift (Metcalfe 1993 Replication)

## 1. Exact Dataset & Preprocessing State
```json
{
  "primary_bom": "Skousen Earliest Text (Pipeline A raw & Pipeline B KJV+formula masked)",
  "dictation_order": [
    "Mosiah",
    "Alma",
    "Helaman",
    "3 Nephi",
    "4 Nephi",
    "Mormon",
    "Ether",
    "Moroni",
    "1 Nephi",
    "2 Nephi",
    "Jacob",
    "Enos",
    "Jarom",
    "Omni",
    "Words of Mormon"
  ],
  "canonical_order": [
    "1 Nephi",
    "2 Nephi",
    "Jacob",
    "Enos",
    "Jarom",
    "Omni",
    "Words of Mormon",
    "Mosiah",
    "Alma",
    "Helaman",
    "3 Nephi",
    "4 Nephi",
    "Mormon",
    "Ether",
    "Moroni"
  ],
  "n_marker_pairs": 13,
  "permutation_iterations": 10000
}
```

## 2. Control-Group Sanity Check
```json
{
  "note": "Exact same marker pairs tested under both 1829 Mosiah-priority dictation order and canonical order with 10,000-iteration permutation tests to guard against post-hoc ordering bias.",
  "pipeline_b_removes_kjv_isaiah_malachi": true
}
```

## 3. Primary Results
```json
{
  "raw": {
    "large_vs_small_therefore_wherefore": {
      "large_plates_therefore": 626,
      "large_plates_wherefore": 108,
      "large_therefore_share": 0.8529,
      "small_plates_therefore": 43,
      "small_plates_wherefore": 314,
      "small_therefore_share": 0.1204,
      "odds_ratio": 42.326,
      "fisher_exact_p": 1.131923415502596e-127
    },
    "dictation_order_tests": {
      "therefore_vs_wherefore": {
        "word_a": "therefore",
        "word_b": "wherefore",
        "spearman_rho": -0.8305,
        "spearman_p": 0.000235,
        "permutation_p_10k": 0.0004,
        "changepoint": {
          "split_after_index": 6,
          "K": 49.0,
          "p_approx": 0.014893
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "therefore": 123,
            "wherefore": 1,
            "total": 124,
            "share_a": 0.9919
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "therefore": 289,
            "wherefore": 3,
            "total": 292,
            "share_a": 0.9897
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "therefore": 63,
            "wherefore": 0,
            "total": 63,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "therefore": 98,
            "wherefore": 3,
            "total": 101,
            "share_a": 0.9703
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "therefore": 5,
            "wherefore": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "therefore": 22,
            "wherefore": 0,
            "total": 22,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "therefore": 26,
            "wherefore": 63,
            "total": 89,
            "share_a": 0.2921
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "therefore": 0,
            "wherefore": 38,
            "total": 38,
            "share_a": 0.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "therefore": 13,
            "wherefore": 101,
            "total": 114,
            "share_a": 0.114
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "therefore": 29,
            "wherefore": 140,
            "total": 169,
            "share_a": 0.1716
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "therefore": 1,
            "wherefore": 53,
            "total": 54,
            "share_a": 0.0185
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "therefore": 0,
            "wherefore": 3,
            "total": 3,
            "share_a": 0.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "therefore": 0,
            "wherefore": 5,
            "total": 5,
            "share_a": 0.0
          }
        ]
      },
      "exceeding_vs_exceedingly": {
        "word_a": "exceeding",
        "word_b": "exceedingly",
        "spearman_rho": -0.1926,
        "spearman_p": 0.548603,
        "permutation_p_10k": 0.549245,
        "changepoint": {
          "split_after_index": 6,
          "K": 24.0,
          "p_approx": 0.315686
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "exceeding": 12,
            "exceedingly": 12,
            "total": 24,
            "share_a": 0.5
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "exceeding": 82,
            "exceedingly": 31,
            "total": 113,
            "share_a": 0.7257
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "exceeding": 28,
            "exceedingly": 7,
            "total": 35,
            "share_a": 0.8
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "exceeding": 17,
            "exceedingly": 3,
            "total": 20,
            "share_a": 0.85
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "exceeding": 6,
            "exceedingly": 2,
            "total": 8,
            "share_a": 0.75
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "exceeding": 5,
            "exceedingly": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "exceeding": 34,
            "exceedingly": 3,
            "total": 37,
            "share_a": 0.9189
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "exceeding": 2,
            "exceedingly": 3,
            "total": 5,
            "share_a": 0.4
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "exceeding": 22,
            "exceedingly": 16,
            "total": 38,
            "share_a": 0.5789
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "exceeding": 5,
            "exceedingly": 3,
            "total": 8,
            "share_a": 0.625
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "exceeding": 2,
            "exceedingly": 5,
            "total": 7,
            "share_a": 0.2857
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "exceeding": 3,
            "exceedingly": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "exceeding": 4,
            "exceedingly": 1,
            "total": 5,
            "share_a": 0.8
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "exceeding": 1,
            "exceedingly": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "exceeding": 0,
            "exceedingly": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "saith_vs_said": {
        "word_a": "saith",
        "word_b": "said",
        "spearman_rho": 0.0091,
        "spearman_p": 0.978837,
        "permutation_p_10k": 0.990401,
        "changepoint": {
          "split_after_index": 4,
          "K": 12.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "saith": 43,
            "said": 53,
            "total": 96,
            "share_a": 0.4479
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "saith": 140,
            "said": 137,
            "total": 277,
            "share_a": 0.5054
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "saith": 33,
            "said": 25,
            "total": 58,
            "share_a": 0.569
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "saith": 64,
            "said": 26,
            "total": 90,
            "share_a": 0.7111
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "saith": 6,
            "said": 2,
            "total": 8,
            "share_a": 0.75
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "saith": 10,
            "said": 33,
            "total": 43,
            "share_a": 0.2326
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "saith": 2,
            "said": 7,
            "total": 9,
            "share_a": 0.2222
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "saith": 60,
            "said": 59,
            "total": 119,
            "share_a": 0.5042
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "saith": 56,
            "said": 29,
            "total": 85,
            "share_a": 0.6588
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "saith": 49,
            "said": 8,
            "total": 57,
            "share_a": 0.8596
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "saith": 2,
            "said": 4,
            "total": 6,
            "share_a": 0.3333
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "hath_vs_has": {
        "word_a": "hath",
        "word_b": "has",
        "spearman_rho": 0.4802,
        "spearman_p": 0.160067,
        "permutation_p_10k": 0.167483,
        "changepoint": {
          "split_after_index": 6,
          "K": 16.0,
          "p_approx": 0.494991
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "hath": 138,
            "has": 12,
            "total": 150,
            "share_a": 0.92
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "hath": 180,
            "has": 40,
            "total": 220,
            "share_a": 0.8182
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "hath": 66,
            "has": 4,
            "total": 70,
            "share_a": 0.9429
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "hath": 84,
            "has": 0,
            "total": 84,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "hath": 0,
            "has": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "hath": 31,
            "has": 6,
            "total": 37,
            "share_a": 0.8378
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "hath": 23,
            "has": 4,
            "total": 27,
            "share_a": 0.8519
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "hath": 30,
            "has": 5,
            "total": 35,
            "share_a": 0.8571
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "hath": 91,
            "has": 2,
            "total": 93,
            "share_a": 0.9785
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "hath": 132,
            "has": 1,
            "total": 133,
            "share_a": 0.9925
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "hath": 33,
            "has": 0,
            "total": 33,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "hath": 1,
            "has": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "hath": 1,
            "has": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "hath": 0,
            "has": 1,
            "total": 1,
            "share_a": 0.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "hath": 1,
            "has": 1,
            "total": 2,
            "share_a": 0.5
          }
        ]
      },
      "doth_vs_does": {
        "word_a": "doth",
        "word_b": "does",
        "spearman_rho": 0.4082,
        "spearman_p": 0.363217,
        "permutation_p_10k": 0.580342,
        "changepoint": {
          "split_after_index": 1,
          "K": 5.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "doth": 35,
            "does": 0,
            "total": 35,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "doth": 61,
            "does": 7,
            "total": 68,
            "share_a": 0.8971
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "doth": 17,
            "does": 0,
            "total": 17,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "doth": 6,
            "does": 0,
            "total": 6,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "doth": 3,
            "does": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "doth": 6,
            "does": 0,
            "total": 6,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "doth": 5,
            "does": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "doth": 8,
            "does": 0,
            "total": 8,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "ye_vs_you": {
        "word_a": "ye",
        "word_b": "you",
        "spearman_rho": 0.3846,
        "spearman_p": 0.21702,
        "permutation_p_10k": 0.217978,
        "changepoint": {
          "split_after_index": 3,
          "K": 18.0,
          "p_approx": 0.707998
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "ye": 233,
            "you": 196,
            "total": 429,
            "share_a": 0.5431
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "ye": 611,
            "you": 350,
            "total": 961,
            "share_a": 0.6358
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "ye": 191,
            "you": 93,
            "total": 284,
            "share_a": 0.6725
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "ye": 310,
            "you": 210,
            "total": 520,
            "share_a": 0.5962
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "ye": 1,
            "you": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "ye": 116,
            "you": 39,
            "total": 155,
            "share_a": 0.7484
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "ye": 73,
            "you": 29,
            "total": 102,
            "share_a": 0.7157
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "ye": 79,
            "you": 53,
            "total": 132,
            "share_a": 0.5985
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "ye": 101,
            "you": 29,
            "total": 130,
            "share_a": 0.7769
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "ye": 204,
            "you": 109,
            "total": 313,
            "share_a": 0.6518
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "ye": 76,
            "you": 55,
            "total": 131,
            "share_a": 0.5802
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "ye": 4,
            "you": 2,
            "total": 6,
            "share_a": 0.6667
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "ye": 3,
            "you": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "ye": 5,
            "you": 1,
            "total": 6,
            "share_a": 0.8333
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "ye": 0,
            "you": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "whoso_vs_whosoever": {
        "word_a": "whoso",
        "word_b": "whosoever",
        "spearman_rho": 0.971,
        "spearman_p": 0.001249,
        "permutation_p_10k": 0.010999,
        "changepoint": {
          "split_after_index": 2,
          "K": 9.0,
          "p_approx": 0.290711
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "whoso": 0,
            "whosoever": 21,
            "total": 21,
            "share_a": 0.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "whoso": 0,
            "whosoever": 30,
            "total": 30,
            "share_a": 0.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "whoso": 1,
            "whosoever": 9,
            "total": 10,
            "share_a": 0.1
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "whoso": 17,
            "whosoever": 15,
            "total": 32,
            "share_a": 0.5312
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "whoso": 3,
            "whosoever": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "whoso": 11,
            "whosoever": 0,
            "total": 11,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "whoso": 2,
            "whosoever": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "whoso": 5,
            "whosoever": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "whoso": 3,
            "whosoever": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "whoso": 1,
            "whosoever": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "unto_vs_to": {
        "word_a": "unto",
        "word_b": "to",
        "spearman_rho": -0.0214,
        "spearman_p": 0.939578,
        "permutation_p_10k": 0.943606,
        "changepoint": {
          "split_after_index": 11,
          "K": 28.0,
          "p_approx": 0.541442
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "unto": 267,
            "to": 897,
            "total": 1164,
            "share_a": 0.2294
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "unto": 969,
            "to": 2480,
            "total": 3449,
            "share_a": 0.281
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "unto": 313,
            "to": 510,
            "total": 823,
            "share_a": 0.3803
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "unto": 528,
            "to": 553,
            "total": 1081,
            "share_a": 0.4884
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "unto": 10,
            "to": 52,
            "total": 62,
            "share_a": 0.1613
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "unto": 115,
            "to": 221,
            "total": 336,
            "share_a": 0.3423
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "unto": 233,
            "to": 399,
            "total": 632,
            "share_a": 0.3687
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "unto": 116,
            "to": 118,
            "total": 234,
            "share_a": 0.4957
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "unto": 411,
            "to": 554,
            "total": 965,
            "share_a": 0.4259
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "unto": 466,
            "to": 445,
            "total": 911,
            "share_a": 0.5115
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "unto": 163,
            "to": 179,
            "total": 342,
            "share_a": 0.4766
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "unto": 22,
            "to": 26,
            "total": 48,
            "share_a": 0.4583
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "unto": 7,
            "to": 19,
            "total": 26,
            "share_a": 0.2692
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "unto": 12,
            "to": 34,
            "total": 46,
            "share_a": 0.2609
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "unto": 3,
            "to": 26,
            "total": 29,
            "share_a": 0.1034
          }
        ]
      },
      "into_vs_in": {
        "word_a": "into",
        "word_b": "in",
        "spearman_rho": 0.2821,
        "spearman_p": 0.308284,
        "permutation_p_10k": 0.312269,
        "changepoint": {
          "split_after_index": 9,
          "K": 32.0,
          "p_approx": 0.362939
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "into": 92,
            "in": 392,
            "total": 484,
            "share_a": 0.1901
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "into": 255,
            "in": 1129,
            "total": 1384,
            "share_a": 0.1842
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "into": 62,
            "in": 310,
            "total": 372,
            "share_a": 0.1667
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "into": 70,
            "in": 423,
            "total": 493,
            "share_a": 0.142
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "into": 4,
            "in": 45,
            "total": 49,
            "share_a": 0.0816
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "into": 11,
            "in": 137,
            "total": 148,
            "share_a": 0.0743
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "into": 29,
            "in": 273,
            "total": 302,
            "share_a": 0.096
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "into": 3,
            "in": 88,
            "total": 91,
            "share_a": 0.033
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "into": 78,
            "in": 306,
            "total": 384,
            "share_a": 0.2031
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "into": 36,
            "in": 415,
            "total": 451,
            "share_a": 0.0798
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "into": 33,
            "in": 116,
            "total": 149,
            "share_a": 0.2215
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "into": 3,
            "in": 26,
            "total": 29,
            "share_a": 0.1034
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "into": 2,
            "in": 11,
            "total": 13,
            "share_a": 0.1538
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "into": 10,
            "in": 26,
            "total": 36,
            "share_a": 0.2778
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "into": 5,
            "in": 6,
            "total": 11,
            "share_a": 0.4545
          }
        ]
      },
      "behold_vs_lo": {
        "word_a": "behold",
        "word_b": "lo",
        "spearman_rho": -0.1543,
        "spearman_p": 0.614737,
        "permutation_p_10k": 0.766723,
        "changepoint": {
          "split_after_index": 7,
          "K": 8.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "behold": 97,
            "lo": 0,
            "total": 97,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "behold": 576,
            "lo": 0,
            "total": 576,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "behold": 214,
            "lo": 0,
            "total": 214,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "behold": 161,
            "lo": 0,
            "total": 161,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "behold": 2,
            "lo": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "behold": 85,
            "lo": 0,
            "total": 85,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "behold": 59,
            "lo": 0,
            "total": 59,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "behold": 44,
            "lo": 0,
            "total": 44,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "behold": 136,
            "lo": 0,
            "total": 136,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "behold": 164,
            "lo": 1,
            "total": 165,
            "share_a": 0.9939
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "behold": 74,
            "lo": 0,
            "total": 74,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "behold": 4,
            "lo": 0,
            "total": 4,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "behold": 5,
            "lo": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "behold": 14,
            "lo": 0,
            "total": 14,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "behold": 5,
            "lo": 0,
            "total": 5,
            "share_a": 1.0
          }
        ]
      },
      "because_vs_forasmuch": {
        "word_a": "because",
        "word_b": "forasmuch",
        "spearman_rho": -0.4,
        "spearman_p": 0.222868,
        "permutation_p_10k": 0.362064,
        "changepoint": {
          "split_after_index": 8,
          "K": 9.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "because": 70,
            "forasmuch": 0,
            "total": 70,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "because": 212,
            "forasmuch": 0,
            "total": 212,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "because": 93,
            "forasmuch": 0,
            "total": 93,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "because": 97,
            "forasmuch": 0,
            "total": 97,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "because": 9,
            "forasmuch": 0,
            "total": 9,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "because": 41,
            "forasmuch": 0,
            "total": 41,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "because": 47,
            "forasmuch": 0,
            "total": 47,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "because": 16,
            "forasmuch": 0,
            "total": 16,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "because": 80,
            "forasmuch": 0,
            "total": 80,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "because": 89,
            "forasmuch": 2,
            "total": 91,
            "share_a": 0.978
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "because": 40,
            "forasmuch": 0,
            "total": 40,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          }
        ]
      },
      "nevertheless_vs_notwithstanding": {
        "word_a": "nevertheless",
        "word_b": "notwithstanding",
        "spearman_rho": -0.0669,
        "spearman_p": 0.864127,
        "permutation_p_10k": 0.866813,
        "changepoint": {
          "split_after_index": 4,
          "K": 9.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "nevertheless": 19,
            "notwithstanding": 4,
            "total": 23,
            "share_a": 0.8261
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "nevertheless": 60,
            "notwithstanding": 22,
            "total": 82,
            "share_a": 0.7317
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "nevertheless": 13,
            "notwithstanding": 10,
            "total": 23,
            "share_a": 0.5652
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "nevertheless": 13,
            "notwithstanding": 7,
            "total": 20,
            "share_a": 0.65
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "nevertheless": 1,
            "notwithstanding": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "nevertheless": 14,
            "notwithstanding": 1,
            "total": 15,
            "share_a": 0.9333
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "nevertheless": 0,
            "notwithstanding": 2,
            "total": 2,
            "share_a": 0.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "nevertheless": 19,
            "notwithstanding": 3,
            "total": 22,
            "share_a": 0.8636
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "nevertheless": 23,
            "notwithstanding": 8,
            "total": 31,
            "share_a": 0.7419
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "nevertheless": 1,
            "notwithstanding": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "nevertheless": 2,
            "notwithstanding": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "yea_vs_yes": {
        "word_a": "yea",
        "word_b": "yes",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "yea": 132,
            "yes": 0,
            "total": 132,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "yea": 568,
            "yes": 0,
            "total": 568,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "yea": 166,
            "yes": 0,
            "total": 166,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "yea": 75,
            "yes": 0,
            "total": 75,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "yea": 10,
            "yes": 0,
            "total": 10,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "yea": 31,
            "yes": 0,
            "total": 31,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "yea": 25,
            "yes": 0,
            "total": 25,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "yea": 7,
            "yes": 0,
            "total": 7,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "yea": 119,
            "yes": 0,
            "total": 119,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "yea": 95,
            "yes": 0,
            "total": 95,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "yea": 13,
            "yes": 0,
            "total": 13,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "yea": 1,
            "yes": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "yea": 4,
            "yes": 0,
            "total": 4,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          }
        ]
      }
    },
    "canonical_order_tests": {
      "therefore_vs_wherefore": {
        "word_a": "therefore",
        "word_b": "wherefore",
        "spearman_rho": 0.3884,
        "spearman_p": 0.169898,
        "permutation_p_10k": 0.169683,
        "changepoint": {
          "split_after_index": 5,
          "K": 39.0,
          "p_approx": 0.089731
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "therefore": 13,
            "wherefore": 101,
            "total": 114,
            "share_a": 0.114
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "therefore": 29,
            "wherefore": 140,
            "total": 169,
            "share_a": 0.1716
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "therefore": 1,
            "wherefore": 53,
            "total": 54,
            "share_a": 0.0185
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "therefore": 0,
            "wherefore": 3,
            "total": 3,
            "share_a": 0.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "therefore": 0,
            "wherefore": 5,
            "total": 5,
            "share_a": 0.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "therefore": 123,
            "wherefore": 1,
            "total": 124,
            "share_a": 0.9919
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "therefore": 289,
            "wherefore": 3,
            "total": 292,
            "share_a": 0.9897
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "therefore": 63,
            "wherefore": 0,
            "total": 63,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "therefore": 98,
            "wherefore": 3,
            "total": 101,
            "share_a": 0.9703
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "therefore": 5,
            "wherefore": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "therefore": 22,
            "wherefore": 0,
            "total": 22,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "therefore": 26,
            "wherefore": 63,
            "total": 89,
            "share_a": 0.2921
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "therefore": 0,
            "wherefore": 38,
            "total": 38,
            "share_a": 0.0
          }
        ]
      },
      "exceeding_vs_exceedingly": {
        "word_a": "exceeding",
        "word_b": "exceedingly",
        "spearman_rho": 0.4378,
        "spearman_p": 0.154586,
        "permutation_p_10k": 0.151385,
        "changepoint": {
          "split_after_index": 5,
          "K": 23.0,
          "p_approx": 0.36701
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "exceeding": 22,
            "exceedingly": 16,
            "total": 38,
            "share_a": 0.5789
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "exceeding": 5,
            "exceedingly": 3,
            "total": 8,
            "share_a": 0.625
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "exceeding": 2,
            "exceedingly": 5,
            "total": 7,
            "share_a": 0.2857
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "exceeding": 3,
            "exceedingly": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "exceeding": 4,
            "exceedingly": 1,
            "total": 5,
            "share_a": 0.8
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "exceeding": 1,
            "exceedingly": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "exceeding": 0,
            "exceedingly": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "exceeding": 12,
            "exceedingly": 12,
            "total": 24,
            "share_a": 0.5
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "exceeding": 82,
            "exceedingly": 31,
            "total": 113,
            "share_a": 0.7257
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "exceeding": 28,
            "exceedingly": 7,
            "total": 35,
            "share_a": 0.8
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "exceeding": 17,
            "exceedingly": 3,
            "total": 20,
            "share_a": 0.85
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "exceeding": 6,
            "exceedingly": 2,
            "total": 8,
            "share_a": 0.75
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "exceeding": 5,
            "exceedingly": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "exceeding": 34,
            "exceedingly": 3,
            "total": 37,
            "share_a": 0.9189
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "exceeding": 2,
            "exceedingly": 3,
            "total": 5,
            "share_a": 0.4
          }
        ]
      },
      "saith_vs_said": {
        "word_a": "saith",
        "word_b": "said",
        "spearman_rho": -0.2909,
        "spearman_p": 0.385457,
        "permutation_p_10k": 0.393261,
        "changepoint": {
          "split_after_index": 8,
          "K": 18.0,
          "p_approx": 0.524298
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "saith": 60,
            "said": 59,
            "total": 119,
            "share_a": 0.5042
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "saith": 56,
            "said": 29,
            "total": 85,
            "share_a": 0.6588
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "saith": 49,
            "said": 8,
            "total": 57,
            "share_a": 0.8596
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "saith": 2,
            "said": 4,
            "total": 6,
            "share_a": 0.3333
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "saith": 43,
            "said": 53,
            "total": 96,
            "share_a": 0.4479
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "saith": 140,
            "said": 137,
            "total": 277,
            "share_a": 0.5054
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "saith": 33,
            "said": 25,
            "total": 58,
            "share_a": 0.569
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "saith": 64,
            "said": 26,
            "total": 90,
            "share_a": 0.7111
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "saith": 6,
            "said": 2,
            "total": 8,
            "share_a": 0.75
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "saith": 10,
            "said": 33,
            "total": 43,
            "share_a": 0.2326
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "saith": 2,
            "said": 7,
            "total": 9,
            "share_a": 0.2222
          }
        ]
      },
      "hath_vs_has": {
        "word_a": "hath",
        "word_b": "has",
        "spearman_rho": -0.4924,
        "spearman_p": 0.14823,
        "permutation_p_10k": 0.149785,
        "changepoint": {
          "split_after_index": 2,
          "K": 16.0,
          "p_approx": 0.494991
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "hath": 91,
            "has": 2,
            "total": 93,
            "share_a": 0.9785
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "hath": 132,
            "has": 1,
            "total": 133,
            "share_a": 0.9925
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "hath": 33,
            "has": 0,
            "total": 33,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "hath": 1,
            "has": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "hath": 1,
            "has": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "hath": 0,
            "has": 1,
            "total": 1,
            "share_a": 0.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "hath": 1,
            "has": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "hath": 138,
            "has": 12,
            "total": 150,
            "share_a": 0.92
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "hath": 180,
            "has": 40,
            "total": 220,
            "share_a": 0.8182
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "hath": 66,
            "has": 4,
            "total": 70,
            "share_a": 0.9429
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "hath": 84,
            "has": 0,
            "total": 84,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "hath": 0,
            "has": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "hath": 31,
            "has": 6,
            "total": 37,
            "share_a": 0.8378
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "hath": 23,
            "has": 4,
            "total": 27,
            "share_a": 0.8519
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "hath": 30,
            "has": 5,
            "total": 35,
            "share_a": 0.8571
          }
        ]
      },
      "doth_vs_does": {
        "word_a": "doth",
        "word_b": "does",
        "spearman_rho": 0.0,
        "spearman_p": 1.0,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 2,
          "K": 3.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "doth": 5,
            "does": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "doth": 8,
            "does": 0,
            "total": 8,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "doth": 35,
            "does": 0,
            "total": 35,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "doth": 61,
            "does": 7,
            "total": 68,
            "share_a": 0.8971
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "doth": 17,
            "does": 0,
            "total": 17,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "doth": 6,
            "does": 0,
            "total": 6,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "doth": 3,
            "does": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "doth": 6,
            "does": 0,
            "total": 6,
            "share_a": 1.0
          }
        ]
      },
      "ye_vs_you": {
        "word_a": "ye",
        "word_b": "you",
        "spearman_rho": -0.0769,
        "spearman_p": 0.812183,
        "permutation_p_10k": 0.824118,
        "changepoint": {
          "split_after_index": 4,
          "K": 11.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "ye": 101,
            "you": 29,
            "total": 130,
            "share_a": 0.7769
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "ye": 204,
            "you": 109,
            "total": 313,
            "share_a": 0.6518
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "ye": 76,
            "you": 55,
            "total": 131,
            "share_a": 0.5802
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "ye": 4,
            "you": 2,
            "total": 6,
            "share_a": 0.6667
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "ye": 3,
            "you": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "ye": 5,
            "you": 1,
            "total": 6,
            "share_a": 0.8333
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "ye": 0,
            "you": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "ye": 233,
            "you": 196,
            "total": 429,
            "share_a": 0.5431
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "ye": 611,
            "you": 350,
            "total": 961,
            "share_a": 0.6358
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "ye": 191,
            "you": 93,
            "total": 284,
            "share_a": 0.6725
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "ye": 310,
            "you": 210,
            "total": 520,
            "share_a": 0.5962
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "ye": 1,
            "you": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "ye": 116,
            "you": 39,
            "total": 155,
            "share_a": 0.7484
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "ye": 73,
            "you": 29,
            "total": 102,
            "share_a": 0.7157
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "ye": 79,
            "you": 53,
            "total": 132,
            "share_a": 0.5985
          }
        ]
      },
      "whoso_vs_whosoever": {
        "word_a": "whoso",
        "word_b": "whosoever",
        "spearman_rho": 0.2648,
        "spearman_p": 0.612055,
        "permutation_p_10k": 0.60284,
        "changepoint": {
          "split_after_index": 3,
          "K": 5.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "whoso": 5,
            "whosoever": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "whoso": 3,
            "whosoever": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "whoso": 1,
            "whosoever": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "whoso": 0,
            "whosoever": 21,
            "total": 21,
            "share_a": 0.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "whoso": 0,
            "whosoever": 30,
            "total": 30,
            "share_a": 0.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "whoso": 1,
            "whosoever": 9,
            "total": 10,
            "share_a": 0.1
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "whoso": 17,
            "whosoever": 15,
            "total": 32,
            "share_a": 0.5312
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "whoso": 3,
            "whosoever": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "whoso": 11,
            "whosoever": 0,
            "total": 11,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "whoso": 2,
            "whosoever": 0,
            "total": 2,
            "share_a": 1.0
          }
        ]
      },
      "unto_vs_to": {
        "word_a": "unto",
        "word_b": "to",
        "spearman_rho": -0.1286,
        "spearman_p": 0.647916,
        "permutation_p_10k": 0.643836,
        "changepoint": {
          "split_after_index": 3,
          "K": 32.0,
          "p_approx": 0.362939
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "unto": 411,
            "to": 554,
            "total": 965,
            "share_a": 0.4259
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "unto": 466,
            "to": 445,
            "total": 911,
            "share_a": 0.5115
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "unto": 163,
            "to": 179,
            "total": 342,
            "share_a": 0.4766
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "unto": 22,
            "to": 26,
            "total": 48,
            "share_a": 0.4583
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "unto": 7,
            "to": 19,
            "total": 26,
            "share_a": 0.2692
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "unto": 12,
            "to": 34,
            "total": 46,
            "share_a": 0.2609
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "unto": 3,
            "to": 26,
            "total": 29,
            "share_a": 0.1034
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "unto": 267,
            "to": 897,
            "total": 1164,
            "share_a": 0.2294
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "unto": 969,
            "to": 2480,
            "total": 3449,
            "share_a": 0.281
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "unto": 313,
            "to": 510,
            "total": 823,
            "share_a": 0.3803
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "unto": 528,
            "to": 553,
            "total": 1081,
            "share_a": 0.4884
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "unto": 10,
            "to": 52,
            "total": 62,
            "share_a": 0.1613
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "unto": 115,
            "to": 221,
            "total": 336,
            "share_a": 0.3423
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "unto": 233,
            "to": 399,
            "total": 632,
            "share_a": 0.3687
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "unto": 116,
            "to": 118,
            "total": 234,
            "share_a": 0.4957
          }
        ]
      },
      "into_vs_in": {
        "word_a": "into",
        "word_b": "in",
        "spearman_rho": -0.5214,
        "spearman_p": 0.046219,
        "permutation_p_10k": 0.048795,
        "changepoint": {
          "split_after_index": 9,
          "K": 42.0,
          "p_approx": 0.105731
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "into": 78,
            "in": 306,
            "total": 384,
            "share_a": 0.2031
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "into": 36,
            "in": 415,
            "total": 451,
            "share_a": 0.0798
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "into": 33,
            "in": 116,
            "total": 149,
            "share_a": 0.2215
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "into": 3,
            "in": 26,
            "total": 29,
            "share_a": 0.1034
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "into": 2,
            "in": 11,
            "total": 13,
            "share_a": 0.1538
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "into": 10,
            "in": 26,
            "total": 36,
            "share_a": 0.2778
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "into": 5,
            "in": 6,
            "total": 11,
            "share_a": 0.4545
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "into": 92,
            "in": 392,
            "total": 484,
            "share_a": 0.1901
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "into": 255,
            "in": 1129,
            "total": 1384,
            "share_a": 0.1842
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "into": 62,
            "in": 310,
            "total": 372,
            "share_a": 0.1667
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "into": 70,
            "in": 423,
            "total": 493,
            "share_a": 0.142
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "into": 4,
            "in": 45,
            "total": 49,
            "share_a": 0.0816
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "into": 11,
            "in": 137,
            "total": 148,
            "share_a": 0.0743
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "into": 29,
            "in": 273,
            "total": 302,
            "share_a": 0.096
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "into": 3,
            "in": 88,
            "total": 91,
            "share_a": 0.033
          }
        ]
      },
      "behold_vs_lo": {
        "word_a": "behold",
        "word_b": "lo",
        "spearman_rho": 0.3858,
        "spearman_p": 0.192978,
        "permutation_p_10k": 0.312169,
        "changepoint": {
          "split_after_index": 1,
          "K": 11.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "behold": 136,
            "lo": 0,
            "total": 136,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "behold": 164,
            "lo": 1,
            "total": 165,
            "share_a": 0.9939
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "behold": 74,
            "lo": 0,
            "total": 74,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "behold": 4,
            "lo": 0,
            "total": 4,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "behold": 5,
            "lo": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "behold": 14,
            "lo": 0,
            "total": 14,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "behold": 5,
            "lo": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "behold": 97,
            "lo": 0,
            "total": 97,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "behold": 576,
            "lo": 0,
            "total": 576,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "behold": 214,
            "lo": 0,
            "total": 214,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "behold": 161,
            "lo": 0,
            "total": 161,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "behold": 2,
            "lo": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "behold": 85,
            "lo": 0,
            "total": 85,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "behold": 59,
            "lo": 0,
            "total": 59,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "behold": 44,
            "lo": 0,
            "total": 44,
            "share_a": 1.0
          }
        ]
      },
      "because_vs_forasmuch": {
        "word_a": "because",
        "word_b": "forasmuch",
        "spearman_rho": 0.4,
        "spearman_p": 0.222868,
        "permutation_p_10k": 0.366163,
        "changepoint": {
          "split_after_index": 1,
          "K": 9.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "because": 80,
            "forasmuch": 0,
            "total": 80,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "because": 89,
            "forasmuch": 2,
            "total": 91,
            "share_a": 0.978
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "because": 40,
            "forasmuch": 0,
            "total": 40,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "because": 70,
            "forasmuch": 0,
            "total": 70,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "because": 212,
            "forasmuch": 0,
            "total": 212,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "because": 93,
            "forasmuch": 0,
            "total": 93,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "because": 97,
            "forasmuch": 0,
            "total": 97,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "because": 9,
            "forasmuch": 0,
            "total": 9,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "because": 41,
            "forasmuch": 0,
            "total": 41,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "because": 47,
            "forasmuch": 0,
            "total": 47,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "because": 16,
            "forasmuch": 0,
            "total": 16,
            "share_a": 1.0
          }
        ]
      },
      "nevertheless_vs_notwithstanding": {
        "word_a": "nevertheless",
        "word_b": "notwithstanding",
        "spearman_rho": -0.1423,
        "spearman_p": 0.715032,
        "permutation_p_10k": 0.717228,
        "changepoint": {
          "split_after_index": 1,
          "K": 8.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "nevertheless": 19,
            "notwithstanding": 3,
            "total": 22,
            "share_a": 0.8636
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "nevertheless": 23,
            "notwithstanding": 8,
            "total": 31,
            "share_a": 0.7419
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "nevertheless": 1,
            "notwithstanding": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "nevertheless": 2,
            "notwithstanding": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "nevertheless": 19,
            "notwithstanding": 4,
            "total": 23,
            "share_a": 0.8261
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "nevertheless": 60,
            "notwithstanding": 22,
            "total": 82,
            "share_a": 0.7317
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "nevertheless": 13,
            "notwithstanding": 10,
            "total": 23,
            "share_a": 0.5652
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "nevertheless": 13,
            "notwithstanding": 7,
            "total": 20,
            "share_a": 0.65
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "nevertheless": 1,
            "notwithstanding": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "nevertheless": 14,
            "notwithstanding": 1,
            "total": 15,
            "share_a": 0.9333
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "nevertheless": 0,
            "notwithstanding": 2,
            "total": 2,
            "share_a": 0.0
          }
        ]
      },
      "yea_vs_yes": {
        "word_a": "yea",
        "word_b": "yes",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "yea": 119,
            "yes": 0,
            "total": 119,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "yea": 95,
            "yes": 0,
            "total": 95,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "yea": 13,
            "yes": 0,
            "total": 13,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "yea": 1,
            "yes": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "yea": 4,
            "yes": 0,
            "total": 4,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "yea": 132,
            "yes": 0,
            "total": 132,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "yea": 568,
            "yes": 0,
            "total": 568,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "yea": 166,
            "yes": 0,
            "total": 166,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "yea": 75,
            "yes": 0,
            "total": 75,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "yea": 10,
            "yes": 0,
            "total": 10,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "yea": 31,
            "yes": 0,
            "total": 31,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "yea": 25,
            "yes": 0,
            "total": 25,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "yea": 7,
            "yes": 0,
            "total": 7,
            "share_a": 1.0
          }
        ]
      }
    }
  },
  "controlled": {
    "large_vs_small_therefore_wherefore": {
      "large_plates_therefore": 608,
      "large_plates_wherefore": 104,
      "large_therefore_share": 0.8539,
      "small_plates_therefore": 21,
      "small_plates_wherefore": 306,
      "small_therefore_share": 0.0642,
      "odds_ratio": 85.187,
      "fisher_exact_p": 8.9179720850955e-142
    },
    "dictation_order_tests": {
      "therefore_vs_wherefore": {
        "word_a": "therefore",
        "word_b": "wherefore",
        "spearman_rho": -0.8489,
        "spearman_p": 0.000242,
        "permutation_p_10k": 0.0005,
        "changepoint": {
          "split_after_index": 5,
          "K": 42.0,
          "p_approx": 0.022818
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "therefore": 120,
            "wherefore": 0,
            "total": 120,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "therefore": 289,
            "wherefore": 3,
            "total": 292,
            "share_a": 0.9897
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "therefore": 62,
            "wherefore": 0,
            "total": 62,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "therefore": 84,
            "wherefore": 1,
            "total": 85,
            "share_a": 0.9882
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "therefore": 5,
            "wherefore": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "therefore": 22,
            "wherefore": 0,
            "total": 22,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "therefore": 26,
            "wherefore": 62,
            "total": 88,
            "share_a": 0.2955
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "therefore": 0,
            "wherefore": 38,
            "total": 38,
            "share_a": 0.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "therefore": 13,
            "wherefore": 99,
            "total": 112,
            "share_a": 0.1161
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "therefore": 7,
            "wherefore": 135,
            "total": 142,
            "share_a": 0.0493
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "therefore": 1,
            "wherefore": 53,
            "total": 54,
            "share_a": 0.0185
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "therefore": 0,
            "wherefore": 3,
            "total": 3,
            "share_a": 0.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "therefore": 0,
            "wherefore": 4,
            "total": 4,
            "share_a": 0.0
          }
        ]
      },
      "exceeding_vs_exceedingly": {
        "word_a": "exceeding",
        "word_b": "exceedingly",
        "spearman_rho": -0.1926,
        "spearman_p": 0.548603,
        "permutation_p_10k": 0.549345,
        "changepoint": {
          "split_after_index": 6,
          "K": 24.0,
          "p_approx": 0.315686
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "exceeding": 12,
            "exceedingly": 12,
            "total": 24,
            "share_a": 0.5
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "exceeding": 82,
            "exceedingly": 31,
            "total": 113,
            "share_a": 0.7257
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "exceeding": 28,
            "exceedingly": 7,
            "total": 35,
            "share_a": 0.8
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "exceeding": 15,
            "exceedingly": 3,
            "total": 18,
            "share_a": 0.8333
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "exceeding": 6,
            "exceedingly": 2,
            "total": 8,
            "share_a": 0.75
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "exceeding": 5,
            "exceedingly": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "exceeding": 34,
            "exceedingly": 3,
            "total": 37,
            "share_a": 0.9189
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "exceeding": 2,
            "exceedingly": 3,
            "total": 5,
            "share_a": 0.4
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "exceeding": 22,
            "exceedingly": 16,
            "total": 38,
            "share_a": 0.5789
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "exceeding": 5,
            "exceedingly": 3,
            "total": 8,
            "share_a": 0.625
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "exceeding": 2,
            "exceedingly": 5,
            "total": 7,
            "share_a": 0.2857
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "exceeding": 3,
            "exceedingly": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "exceeding": 4,
            "exceedingly": 1,
            "total": 5,
            "share_a": 0.8
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "exceeding": 1,
            "exceedingly": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "exceeding": 0,
            "exceedingly": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "saith_vs_said": {
        "word_a": "saith",
        "word_b": "said",
        "spearman_rho": 0.0592,
        "spearman_p": 0.862673,
        "permutation_p_10k": 0.868713,
        "changepoint": {
          "split_after_index": 4,
          "K": 10.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "saith": 42,
            "said": 52,
            "total": 94,
            "share_a": 0.4468
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "saith": 140,
            "said": 129,
            "total": 269,
            "share_a": 0.5204
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "saith": 32,
            "said": 24,
            "total": 56,
            "share_a": 0.5714
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "saith": 43,
            "said": 20,
            "total": 63,
            "share_a": 0.6825
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "saith": 5,
            "said": 2,
            "total": 7,
            "share_a": 0.7143
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "saith": 10,
            "said": 30,
            "total": 40,
            "share_a": 0.25
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "saith": 2,
            "said": 6,
            "total": 8,
            "share_a": 0.25
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "saith": 52,
            "said": 49,
            "total": 101,
            "share_a": 0.5149
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "saith": 35,
            "said": 15,
            "total": 50,
            "share_a": 0.7
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "saith": 40,
            "said": 7,
            "total": 47,
            "share_a": 0.8511
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "saith": 2,
            "said": 4,
            "total": 6,
            "share_a": 0.3333
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "hath_vs_has": {
        "word_a": "hath",
        "word_b": "has",
        "spearman_rho": 0.4802,
        "spearman_p": 0.160067,
        "permutation_p_10k": 0.163384,
        "changepoint": {
          "split_after_index": 6,
          "K": 16.0,
          "p_approx": 0.494991
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "hath": 126,
            "has": 12,
            "total": 138,
            "share_a": 0.913
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "hath": 179,
            "has": 40,
            "total": 219,
            "share_a": 0.8174
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "hath": 66,
            "has": 4,
            "total": 70,
            "share_a": 0.9429
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "hath": 72,
            "has": 0,
            "total": 72,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "hath": 0,
            "has": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "hath": 31,
            "has": 6,
            "total": 37,
            "share_a": 0.8378
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "hath": 23,
            "has": 4,
            "total": 27,
            "share_a": 0.8519
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "hath": 30,
            "has": 5,
            "total": 35,
            "share_a": 0.8571
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "hath": 69,
            "has": 2,
            "total": 71,
            "share_a": 0.9718
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "hath": 99,
            "has": 1,
            "total": 100,
            "share_a": 0.99
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "hath": 33,
            "has": 0,
            "total": 33,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "hath": 0,
            "has": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "hath": 1,
            "has": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "hath": 0,
            "has": 1,
            "total": 1,
            "share_a": 0.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "hath": 1,
            "has": 1,
            "total": 2,
            "share_a": 0.5
          }
        ]
      },
      "doth_vs_does": {
        "word_a": "doth",
        "word_b": "does",
        "spearman_rho": 0.3928,
        "spearman_p": 0.441113,
        "permutation_p_10k": 0.674533,
        "changepoint": {
          "split_after_index": 1,
          "K": 4.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "doth": 35,
            "does": 0,
            "total": 35,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "doth": 61,
            "does": 7,
            "total": 68,
            "share_a": 0.8971
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "doth": 17,
            "does": 0,
            "total": 17,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "doth": 2,
            "does": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "doth": 3,
            "does": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "doth": 6,
            "does": 0,
            "total": 6,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "doth": 5,
            "does": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "doth": 5,
            "does": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "ye_vs_you": {
        "word_a": "ye",
        "word_b": "you",
        "spearman_rho": 0.3147,
        "spearman_p": 0.319139,
        "permutation_p_10k": 0.318968,
        "changepoint": {
          "split_after_index": 3,
          "K": 14.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "ye": 229,
            "you": 192,
            "total": 421,
            "share_a": 0.5439
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "ye": 607,
            "you": 343,
            "total": 950,
            "share_a": 0.6389
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "ye": 185,
            "you": 90,
            "total": 275,
            "share_a": 0.6727
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "ye": 233,
            "you": 148,
            "total": 381,
            "share_a": 0.6115
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "ye": 1,
            "you": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "ye": 113,
            "you": 38,
            "total": 151,
            "share_a": 0.7483
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "ye": 73,
            "you": 29,
            "total": 102,
            "share_a": 0.7157
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "ye": 79,
            "you": 52,
            "total": 131,
            "share_a": 0.6031
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "ye": 85,
            "you": 26,
            "total": 111,
            "share_a": 0.7658
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "ye": 166,
            "you": 99,
            "total": 265,
            "share_a": 0.6264
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "ye": 75,
            "you": 55,
            "total": 130,
            "share_a": 0.5769
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "ye": 4,
            "you": 2,
            "total": 6,
            "share_a": 0.6667
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "ye": 3,
            "you": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "ye": 5,
            "you": 1,
            "total": 6,
            "share_a": 0.8333
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "ye": 0,
            "you": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "whoso_vs_whosoever": {
        "word_a": "whoso",
        "word_b": "whosoever",
        "spearman_rho": 0.971,
        "spearman_p": 0.001249,
        "permutation_p_10k": 0.012599,
        "changepoint": {
          "split_after_index": 2,
          "K": 9.0,
          "p_approx": 0.290711
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "whoso": 0,
            "whosoever": 21,
            "total": 21,
            "share_a": 0.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "whoso": 0,
            "whosoever": 30,
            "total": 30,
            "share_a": 0.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "whoso": 1,
            "whosoever": 7,
            "total": 8,
            "share_a": 0.125
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "whoso": 16,
            "whosoever": 4,
            "total": 20,
            "share_a": 0.8
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "whoso": 3,
            "whosoever": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "whoso": 11,
            "whosoever": 0,
            "total": 11,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "whoso": 2,
            "whosoever": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "whoso": 5,
            "whosoever": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "whoso": 3,
            "whosoever": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "whoso": 1,
            "whosoever": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "unto_vs_to": {
        "word_a": "unto",
        "word_b": "to",
        "spearman_rho": 0.0429,
        "spearman_p": 0.87946,
        "permutation_p_10k": 0.884412,
        "changepoint": {
          "split_after_index": 11,
          "K": 26.0,
          "p_approx": 0.648224
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "unto": 250,
            "to": 714,
            "total": 964,
            "share_a": 0.2593
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "unto": 949,
            "to": 2026,
            "total": 2975,
            "share_a": 0.319
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "unto": 304,
            "to": 382,
            "total": 686,
            "share_a": 0.4431
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "unto": 458,
            "to": 365,
            "total": 823,
            "share_a": 0.5565
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "unto": 10,
            "to": 32,
            "total": 42,
            "share_a": 0.2381
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "unto": 110,
            "to": 161,
            "total": 271,
            "share_a": 0.4059
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "unto": 223,
            "to": 234,
            "total": 457,
            "share_a": 0.488
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "unto": 115,
            "to": 114,
            "total": 229,
            "share_a": 0.5022
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "unto": 372,
            "to": 338,
            "total": 710,
            "share_a": 0.5239
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "unto": 414,
            "to": 295,
            "total": 709,
            "share_a": 0.5839
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "unto": 155,
            "to": 132,
            "total": 287,
            "share_a": 0.5401
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "unto": 22,
            "to": 20,
            "total": 42,
            "share_a": 0.5238
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "unto": 7,
            "to": 15,
            "total": 22,
            "share_a": 0.3182
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "unto": 12,
            "to": 21,
            "total": 33,
            "share_a": 0.3636
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "unto": 3,
            "to": 21,
            "total": 24,
            "share_a": 0.125
          }
        ]
      },
      "into_vs_in": {
        "word_a": "into",
        "word_b": "in",
        "spearman_rho": 0.2679,
        "spearman_p": 0.334444,
        "permutation_p_10k": 0.338066,
        "changepoint": {
          "split_after_index": 9,
          "K": 32.0,
          "p_approx": 0.362939
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "into": 87,
            "in": 375,
            "total": 462,
            "share_a": 0.1883
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "into": 249,
            "in": 1106,
            "total": 1355,
            "share_a": 0.1838
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "into": 60,
            "in": 290,
            "total": 350,
            "share_a": 0.1714
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "into": 56,
            "in": 329,
            "total": 385,
            "share_a": 0.1455
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "into": 4,
            "in": 41,
            "total": 45,
            "share_a": 0.0889
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "into": 10,
            "in": 131,
            "total": 141,
            "share_a": 0.0709
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "into": 29,
            "in": 255,
            "total": 284,
            "share_a": 0.1021
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "into": 3,
            "in": 80,
            "total": 83,
            "share_a": 0.0361
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "into": 77,
            "in": 277,
            "total": 354,
            "share_a": 0.2175
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "into": 18,
            "in": 278,
            "total": 296,
            "share_a": 0.0608
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "into": 33,
            "in": 112,
            "total": 145,
            "share_a": 0.2276
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "into": 3,
            "in": 26,
            "total": 29,
            "share_a": 0.1034
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "into": 2,
            "in": 10,
            "total": 12,
            "share_a": 0.1667
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "into": 10,
            "in": 25,
            "total": 35,
            "share_a": 0.2857
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "into": 5,
            "in": 6,
            "total": 11,
            "share_a": 0.4545
          }
        ]
      },
      "behold_vs_lo": {
        "word_a": "behold",
        "word_b": "lo",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "behold": 91,
            "lo": 0,
            "total": 91,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "behold": 569,
            "lo": 0,
            "total": 569,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "behold": 212,
            "lo": 0,
            "total": 212,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "behold": 148,
            "lo": 0,
            "total": 148,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "behold": 1,
            "lo": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "behold": 84,
            "lo": 0,
            "total": 84,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "behold": 57,
            "lo": 0,
            "total": 57,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "behold": 44,
            "lo": 0,
            "total": 44,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "behold": 122,
            "lo": 0,
            "total": 122,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "behold": 138,
            "lo": 0,
            "total": 138,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "behold": 72,
            "lo": 0,
            "total": 72,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "behold": 3,
            "lo": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "behold": 5,
            "lo": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "behold": 10,
            "lo": 0,
            "total": 10,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "behold": 4,
            "lo": 0,
            "total": 4,
            "share_a": 1.0
          }
        ]
      },
      "because_vs_forasmuch": {
        "word_a": "because",
        "word_b": "forasmuch",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "because": 68,
            "forasmuch": 0,
            "total": 68,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "because": 212,
            "forasmuch": 0,
            "total": 212,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "because": 93,
            "forasmuch": 0,
            "total": 93,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "because": 94,
            "forasmuch": 0,
            "total": 94,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "because": 9,
            "forasmuch": 0,
            "total": 9,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "because": 40,
            "forasmuch": 0,
            "total": 40,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "because": 47,
            "forasmuch": 0,
            "total": 47,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "because": 16,
            "forasmuch": 0,
            "total": 16,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "because": 77,
            "forasmuch": 0,
            "total": 77,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "because": 76,
            "forasmuch": 0,
            "total": 76,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "because": 40,
            "forasmuch": 0,
            "total": 40,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          }
        ]
      },
      "nevertheless_vs_notwithstanding": {
        "word_a": "nevertheless",
        "word_b": "notwithstanding",
        "spearman_rho": -0.0669,
        "spearman_p": 0.864127,
        "permutation_p_10k": 0.870013,
        "changepoint": {
          "split_after_index": 4,
          "K": 9.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "nevertheless": 19,
            "notwithstanding": 4,
            "total": 23,
            "share_a": 0.8261
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "nevertheless": 60,
            "notwithstanding": 22,
            "total": 82,
            "share_a": 0.7317
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "nevertheless": 13,
            "notwithstanding": 10,
            "total": 23,
            "share_a": 0.5652
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "nevertheless": 13,
            "notwithstanding": 7,
            "total": 20,
            "share_a": 0.65
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "nevertheless": 1,
            "notwithstanding": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "nevertheless": 14,
            "notwithstanding": 1,
            "total": 15,
            "share_a": 0.9333
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "nevertheless": 0,
            "notwithstanding": 2,
            "total": 2,
            "share_a": 0.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "nevertheless": 17,
            "notwithstanding": 3,
            "total": 20,
            "share_a": 0.85
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "nevertheless": 22,
            "notwithstanding": 8,
            "total": 30,
            "share_a": 0.7333
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "nevertheless": 1,
            "notwithstanding": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "nevertheless": 2,
            "notwithstanding": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          }
        ]
      },
      "yea_vs_yes": {
        "word_a": "yea",
        "word_b": "yes",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "yea": 132,
            "yes": 0,
            "total": 132,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "alma",
            "book": "Alma",
            "yea": 567,
            "yes": 0,
            "total": 567,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "helaman",
            "book": "Helaman",
            "yea": 164,
            "yes": 0,
            "total": 164,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "yea": 67,
            "yes": 0,
            "total": 67,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "yea": 10,
            "yes": 0,
            "total": 10,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "mormon",
            "book": "Mormon",
            "yea": 31,
            "yes": 0,
            "total": 31,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "ether",
            "book": "Ether",
            "yea": 25,
            "yes": 0,
            "total": 25,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "moroni",
            "book": "Moroni",
            "yea": 7,
            "yes": 0,
            "total": 7,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "yea": 112,
            "yes": 0,
            "total": 112,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "yea": 83,
            "yes": 0,
            "total": 83,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "jacob",
            "book": "Jacob",
            "yea": 13,
            "yes": 0,
            "total": 13,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "enos",
            "book": "Enos",
            "yea": 1,
            "yes": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "jarom",
            "book": "Jarom",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "omni",
            "book": "Omni",
            "yea": 4,
            "yes": 0,
            "total": 4,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          }
        ]
      }
    },
    "canonical_order_tests": {
      "therefore_vs_wherefore": {
        "word_a": "therefore",
        "word_b": "wherefore",
        "spearman_rho": 0.3166,
        "spearman_p": 0.29194,
        "permutation_p_10k": 0.286371,
        "changepoint": {
          "split_after_index": 4,
          "K": 32.0,
          "p_approx": 0.149025
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "therefore": 13,
            "wherefore": 99,
            "total": 112,
            "share_a": 0.1161
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "therefore": 7,
            "wherefore": 135,
            "total": 142,
            "share_a": 0.0493
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "therefore": 1,
            "wherefore": 53,
            "total": 54,
            "share_a": 0.0185
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "therefore": 0,
            "wherefore": 3,
            "total": 3,
            "share_a": 0.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "therefore": 0,
            "wherefore": 6,
            "total": 6,
            "share_a": 0.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "therefore": 0,
            "wherefore": 4,
            "total": 4,
            "share_a": 0.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "therefore": 120,
            "wherefore": 0,
            "total": 120,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "therefore": 289,
            "wherefore": 3,
            "total": 292,
            "share_a": 0.9897
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "therefore": 62,
            "wherefore": 0,
            "total": 62,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "therefore": 84,
            "wherefore": 1,
            "total": 85,
            "share_a": 0.9882
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "therefore": 5,
            "wherefore": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "therefore": 22,
            "wherefore": 0,
            "total": 22,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "therefore": 26,
            "wherefore": 62,
            "total": 88,
            "share_a": 0.2955
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "therefore": 0,
            "wherefore": 38,
            "total": 38,
            "share_a": 0.0
          }
        ]
      },
      "exceeding_vs_exceedingly": {
        "word_a": "exceeding",
        "word_b": "exceedingly",
        "spearman_rho": 0.4378,
        "spearman_p": 0.154586,
        "permutation_p_10k": 0.151285,
        "changepoint": {
          "split_after_index": 5,
          "K": 23.0,
          "p_approx": 0.36701
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "exceeding": 22,
            "exceedingly": 16,
            "total": 38,
            "share_a": 0.5789
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "exceeding": 5,
            "exceedingly": 3,
            "total": 8,
            "share_a": 0.625
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "exceeding": 2,
            "exceedingly": 5,
            "total": 7,
            "share_a": 0.2857
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "exceeding": 3,
            "exceedingly": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "exceeding": 4,
            "exceedingly": 1,
            "total": 5,
            "share_a": 0.8
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "exceeding": 1,
            "exceedingly": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "exceeding": 0,
            "exceedingly": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "exceeding": 12,
            "exceedingly": 12,
            "total": 24,
            "share_a": 0.5
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "exceeding": 82,
            "exceedingly": 31,
            "total": 113,
            "share_a": 0.7257
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "exceeding": 28,
            "exceedingly": 7,
            "total": 35,
            "share_a": 0.8
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "exceeding": 15,
            "exceedingly": 3,
            "total": 18,
            "share_a": 0.8333
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "exceeding": 6,
            "exceedingly": 2,
            "total": 8,
            "share_a": 0.75
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "exceeding": 5,
            "exceedingly": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "exceeding": 34,
            "exceedingly": 3,
            "total": 37,
            "share_a": 0.9189
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "exceeding": 2,
            "exceedingly": 3,
            "total": 5,
            "share_a": 0.4
          }
        ]
      },
      "saith_vs_said": {
        "word_a": "saith",
        "word_b": "said",
        "spearman_rho": -0.3417,
        "spearman_p": 0.303741,
        "permutation_p_10k": 0.30377,
        "changepoint": {
          "split_after_index": 8,
          "K": 18.0,
          "p_approx": 0.524298
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "saith": 52,
            "said": 49,
            "total": 101,
            "share_a": 0.5149
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "saith": 35,
            "said": 15,
            "total": 50,
            "share_a": 0.7
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "saith": 40,
            "said": 7,
            "total": 47,
            "share_a": 0.8511
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "saith": 2,
            "said": 4,
            "total": 6,
            "share_a": 0.3333
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "saith": 42,
            "said": 52,
            "total": 94,
            "share_a": 0.4468
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "saith": 140,
            "said": 129,
            "total": 269,
            "share_a": 0.5204
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "saith": 32,
            "said": 24,
            "total": 56,
            "share_a": 0.5714
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "saith": 43,
            "said": 20,
            "total": 63,
            "share_a": 0.6825
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "saith": 0,
            "said": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "saith": 5,
            "said": 2,
            "total": 7,
            "share_a": 0.7143
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "saith": 10,
            "said": 30,
            "total": 40,
            "share_a": 0.25
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "saith": 2,
            "said": 6,
            "total": 8,
            "share_a": 0.25
          }
        ]
      },
      "hath_vs_has": {
        "word_a": "hath",
        "word_b": "has",
        "spearman_rho": -0.4924,
        "spearman_p": 0.14823,
        "permutation_p_10k": 0.147785,
        "changepoint": {
          "split_after_index": 2,
          "K": 16.0,
          "p_approx": 0.494991
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "hath": 69,
            "has": 2,
            "total": 71,
            "share_a": 0.9718
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "hath": 99,
            "has": 1,
            "total": 100,
            "share_a": 0.99
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "hath": 33,
            "has": 0,
            "total": 33,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "hath": 0,
            "has": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "hath": 1,
            "has": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "hath": 0,
            "has": 1,
            "total": 1,
            "share_a": 0.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "hath": 1,
            "has": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "hath": 126,
            "has": 12,
            "total": 138,
            "share_a": 0.913
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "hath": 179,
            "has": 40,
            "total": 219,
            "share_a": 0.8174
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "hath": 66,
            "has": 4,
            "total": 70,
            "share_a": 0.9429
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "hath": 72,
            "has": 0,
            "total": 72,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "hath": 0,
            "has": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "hath": 31,
            "has": 6,
            "total": 37,
            "share_a": 0.8378
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "hath": 23,
            "has": 4,
            "total": 27,
            "share_a": 0.8519
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "hath": 30,
            "has": 5,
            "total": 35,
            "share_a": 0.8571
          }
        ]
      },
      "doth_vs_does": {
        "word_a": "doth",
        "word_b": "does",
        "spearman_rho": -0.1309,
        "spearman_p": 0.804726,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 2,
          "K": 3.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "doth": 5,
            "does": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "doth": 5,
            "does": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "doth": 35,
            "does": 0,
            "total": 35,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "doth": 61,
            "does": 7,
            "total": 68,
            "share_a": 0.8971
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "doth": 17,
            "does": 0,
            "total": 17,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "doth": 2,
            "does": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "doth": 0,
            "does": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "doth": 1,
            "does": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "doth": 3,
            "does": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "doth": 6,
            "does": 0,
            "total": 6,
            "share_a": 1.0
          }
        ]
      },
      "ye_vs_you": {
        "word_a": "ye",
        "word_b": "you",
        "spearman_rho": -0.0629,
        "spearman_p": 0.845931,
        "permutation_p_10k": 0.854215,
        "changepoint": {
          "split_after_index": 0,
          "K": 9.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "ye": 85,
            "you": 26,
            "total": 111,
            "share_a": 0.7658
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "ye": 166,
            "you": 99,
            "total": 265,
            "share_a": 0.6264
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "ye": 75,
            "you": 55,
            "total": 130,
            "share_a": 0.5769
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "ye": 4,
            "you": 2,
            "total": 6,
            "share_a": 0.6667
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "ye": 3,
            "you": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "ye": 5,
            "you": 1,
            "total": 6,
            "share_a": 0.8333
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "ye": 0,
            "you": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "ye": 229,
            "you": 192,
            "total": 421,
            "share_a": 0.5439
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "ye": 607,
            "you": 343,
            "total": 950,
            "share_a": 0.6389
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "ye": 185,
            "you": 90,
            "total": 275,
            "share_a": 0.6727
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "ye": 233,
            "you": 148,
            "total": 381,
            "share_a": 0.6115
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "ye": 1,
            "you": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "ye": 113,
            "you": 38,
            "total": 151,
            "share_a": 0.7483
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "ye": 73,
            "you": 29,
            "total": 102,
            "share_a": 0.7157
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "ye": 79,
            "you": 52,
            "total": 131,
            "share_a": 0.6031
          }
        ]
      },
      "whoso_vs_whosoever": {
        "word_a": "whoso",
        "word_b": "whosoever",
        "spearman_rho": 0.2648,
        "spearman_p": 0.612055,
        "permutation_p_10k": 0.608039,
        "changepoint": {
          "split_after_index": 3,
          "K": 5.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "whoso": 5,
            "whosoever": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "whoso": 3,
            "whosoever": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "whoso": 1,
            "whosoever": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "whoso": 0,
            "whosoever": 21,
            "total": 21,
            "share_a": 0.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "whoso": 0,
            "whosoever": 30,
            "total": 30,
            "share_a": 0.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "whoso": 1,
            "whosoever": 7,
            "total": 8,
            "share_a": 0.125
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "whoso": 16,
            "whosoever": 4,
            "total": 20,
            "share_a": 0.8
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "whoso": 0,
            "whosoever": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "whoso": 3,
            "whosoever": 1,
            "total": 4,
            "share_a": 0.75
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "whoso": 11,
            "whosoever": 0,
            "total": 11,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "whoso": 2,
            "whosoever": 0,
            "total": 2,
            "share_a": 1.0
          }
        ]
      },
      "unto_vs_to": {
        "word_a": "unto",
        "word_b": "to",
        "spearman_rho": -0.2786,
        "spearman_p": 0.314709,
        "permutation_p_10k": 0.306969,
        "changepoint": {
          "split_after_index": 3,
          "K": 38.0,
          "p_approx": 0.18023
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "unto": 372,
            "to": 338,
            "total": 710,
            "share_a": 0.5239
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "unto": 414,
            "to": 295,
            "total": 709,
            "share_a": 0.5839
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "unto": 155,
            "to": 132,
            "total": 287,
            "share_a": 0.5401
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "unto": 22,
            "to": 20,
            "total": 42,
            "share_a": 0.5238
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "unto": 7,
            "to": 15,
            "total": 22,
            "share_a": 0.3182
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "unto": 12,
            "to": 21,
            "total": 33,
            "share_a": 0.3636
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "unto": 3,
            "to": 21,
            "total": 24,
            "share_a": 0.125
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "unto": 250,
            "to": 714,
            "total": 964,
            "share_a": 0.2593
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "unto": 949,
            "to": 2026,
            "total": 2975,
            "share_a": 0.319
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "unto": 304,
            "to": 382,
            "total": 686,
            "share_a": 0.4431
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "unto": 458,
            "to": 365,
            "total": 823,
            "share_a": 0.5565
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "unto": 10,
            "to": 32,
            "total": 42,
            "share_a": 0.2381
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "unto": 110,
            "to": 161,
            "total": 271,
            "share_a": 0.4059
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "unto": 223,
            "to": 234,
            "total": 457,
            "share_a": 0.488
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "unto": 115,
            "to": 114,
            "total": 229,
            "share_a": 0.5022
          }
        ]
      },
      "into_vs_in": {
        "word_a": "into",
        "word_b": "in",
        "spearman_rho": -0.4821,
        "spearman_p": 0.06875,
        "permutation_p_10k": 0.069393,
        "changepoint": {
          "split_after_index": 9,
          "K": 40.0,
          "p_approx": 0.138967
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "into": 77,
            "in": 277,
            "total": 354,
            "share_a": 0.2175
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "into": 18,
            "in": 278,
            "total": 296,
            "share_a": 0.0608
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "into": 33,
            "in": 112,
            "total": 145,
            "share_a": 0.2276
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "into": 3,
            "in": 26,
            "total": 29,
            "share_a": 0.1034
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "into": 2,
            "in": 10,
            "total": 12,
            "share_a": 0.1667
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "into": 10,
            "in": 25,
            "total": 35,
            "share_a": 0.2857
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "into": 5,
            "in": 6,
            "total": 11,
            "share_a": 0.4545
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "into": 87,
            "in": 375,
            "total": 462,
            "share_a": 0.1883
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "into": 249,
            "in": 1106,
            "total": 1355,
            "share_a": 0.1838
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "into": 60,
            "in": 290,
            "total": 350,
            "share_a": 0.1714
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "into": 56,
            "in": 329,
            "total": 385,
            "share_a": 0.1455
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "into": 4,
            "in": 41,
            "total": 45,
            "share_a": 0.0889
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "into": 10,
            "in": 131,
            "total": 141,
            "share_a": 0.0709
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "into": 29,
            "in": 255,
            "total": 284,
            "share_a": 0.1021
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "into": 3,
            "in": 80,
            "total": 83,
            "share_a": 0.0361
          }
        ]
      },
      "behold_vs_lo": {
        "word_a": "behold",
        "word_b": "lo",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "behold": 122,
            "lo": 0,
            "total": 122,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "behold": 138,
            "lo": 0,
            "total": 138,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "behold": 72,
            "lo": 0,
            "total": 72,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "behold": 3,
            "lo": 0,
            "total": 3,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "behold": 5,
            "lo": 0,
            "total": 5,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "behold": 10,
            "lo": 0,
            "total": 10,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "behold": 4,
            "lo": 0,
            "total": 4,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "behold": 91,
            "lo": 0,
            "total": 91,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "behold": 569,
            "lo": 0,
            "total": 569,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "behold": 212,
            "lo": 0,
            "total": 212,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "behold": 148,
            "lo": 0,
            "total": 148,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "behold": 1,
            "lo": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "behold": 84,
            "lo": 0,
            "total": 84,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "behold": 57,
            "lo": 0,
            "total": 57,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "behold": 44,
            "lo": 0,
            "total": 44,
            "share_a": 1.0
          }
        ]
      },
      "because_vs_forasmuch": {
        "word_a": "because",
        "word_b": "forasmuch",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "because": 77,
            "forasmuch": 0,
            "total": 77,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "because": 76,
            "forasmuch": 0,
            "total": 76,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "because": 40,
            "forasmuch": 0,
            "total": 40,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "because": 1,
            "forasmuch": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "because": 2,
            "forasmuch": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "because": 68,
            "forasmuch": 0,
            "total": 68,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "because": 212,
            "forasmuch": 0,
            "total": 212,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "because": 93,
            "forasmuch": 0,
            "total": 93,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "because": 94,
            "forasmuch": 0,
            "total": 94,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "because": 9,
            "forasmuch": 0,
            "total": 9,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "because": 40,
            "forasmuch": 0,
            "total": 40,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "because": 47,
            "forasmuch": 0,
            "total": 47,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "because": 16,
            "forasmuch": 0,
            "total": 16,
            "share_a": 1.0
          }
        ]
      },
      "nevertheless_vs_notwithstanding": {
        "word_a": "nevertheless",
        "word_b": "notwithstanding",
        "spearman_rho": -0.1423,
        "spearman_p": 0.715032,
        "permutation_p_10k": 0.718928,
        "changepoint": {
          "split_after_index": 1,
          "K": 8.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "nevertheless": 17,
            "notwithstanding": 3,
            "total": 20,
            "share_a": 0.85
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "nevertheless": 22,
            "notwithstanding": 8,
            "total": 30,
            "share_a": 0.7333
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "nevertheless": 1,
            "notwithstanding": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "nevertheless": 2,
            "notwithstanding": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "nevertheless": 0,
            "notwithstanding": 0,
            "total": 0,
            "share_a": null
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "nevertheless": 19,
            "notwithstanding": 4,
            "total": 23,
            "share_a": 0.8261
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "nevertheless": 60,
            "notwithstanding": 22,
            "total": 82,
            "share_a": 0.7317
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "nevertheless": 13,
            "notwithstanding": 10,
            "total": 23,
            "share_a": 0.5652
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "nevertheless": 13,
            "notwithstanding": 7,
            "total": 20,
            "share_a": 0.65
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "nevertheless": 1,
            "notwithstanding": 1,
            "total": 2,
            "share_a": 0.5
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "nevertheless": 5,
            "notwithstanding": 4,
            "total": 9,
            "share_a": 0.5556
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "nevertheless": 14,
            "notwithstanding": 1,
            "total": 15,
            "share_a": 0.9333
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "nevertheless": 0,
            "notwithstanding": 2,
            "total": 2,
            "share_a": 0.0
          }
        ]
      },
      "yea_vs_yes": {
        "word_a": "yea",
        "word_b": "yes",
        "spearman_rho": NaN,
        "spearman_p": NaN,
        "permutation_p_10k": 1.0,
        "changepoint": {
          "split_after_index": 0,
          "K": 0.0,
          "p_approx": 1.0
        },
        "per_book": [
          {
            "order_index": 0,
            "book_slug": "1-nephi",
            "book": "1 Nephi",
            "yea": 112,
            "yes": 0,
            "total": 112,
            "share_a": 1.0
          },
          {
            "order_index": 1,
            "book_slug": "2-nephi",
            "book": "2 Nephi",
            "yea": 83,
            "yes": 0,
            "total": 83,
            "share_a": 1.0
          },
          {
            "order_index": 2,
            "book_slug": "jacob",
            "book": "Jacob",
            "yea": 13,
            "yes": 0,
            "total": 13,
            "share_a": 1.0
          },
          {
            "order_index": 3,
            "book_slug": "enos",
            "book": "Enos",
            "yea": 1,
            "yes": 0,
            "total": 1,
            "share_a": 1.0
          },
          {
            "order_index": 4,
            "book_slug": "jarom",
            "book": "Jarom",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 5,
            "book_slug": "omni",
            "book": "Omni",
            "yea": 4,
            "yes": 0,
            "total": 4,
            "share_a": 1.0
          },
          {
            "order_index": 6,
            "book_slug": "words-of-mormon",
            "book": "Words of Mormon",
            "yea": 2,
            "yes": 0,
            "total": 2,
            "share_a": 1.0
          },
          {
            "order_index": 7,
            "book_slug": "mosiah",
            "book": "Mosiah",
            "yea": 132,
            "yes": 0,
            "total": 132,
            "share_a": 1.0
          },
          {
            "order_index": 8,
            "book_slug": "alma",
            "book": "Alma",
            "yea": 567,
            "yes": 0,
            "total": 567,
            "share_a": 1.0
          },
          {
            "order_index": 9,
            "book_slug": "helaman",
            "book": "Helaman",
            "yea": 164,
            "yes": 0,
            "total": 164,
            "share_a": 1.0
          },
          {
            "order_index": 10,
            "book_slug": "3-nephi",
            "book": "3 Nephi",
            "yea": 67,
            "yes": 0,
            "total": 67,
            "share_a": 1.0
          },
          {
            "order_index": 11,
            "book_slug": "4-nephi",
            "book": "4 Nephi",
            "yea": 10,
            "yes": 0,
            "total": 10,
            "share_a": 1.0
          },
          {
            "order_index": 12,
            "book_slug": "mormon",
            "book": "Mormon",
            "yea": 31,
            "yes": 0,
            "total": 31,
            "share_a": 1.0
          },
          {
            "order_index": 13,
            "book_slug": "ether",
            "book": "Ether",
            "yea": 25,
            "yes": 0,
            "total": 25,
            "share_a": 1.0
          },
          {
            "order_index": 14,
            "book_slug": "moroni",
            "book": "Moroni",
            "yea": 7,
            "yes": 0,
            "total": 7,
            "share_a": 1.0
          }
        ]
      }
    }
  }
}
```

## 4. Falsification & Confounders
- The Large Plates (Mosiah-Moroni) vs. Small Plates (1 Nephi-Words of Mormon) boundary coincides BOTH with the 1829 dictation sequence break AND with the claimed ancient source-plate break (Mormon's abridgment vs. Small Plates authored by Nephi/Jacob).
- A sharp step change right at the Large/Small Plates boundary is therefore compatible with BOTH Hypothesis 1 (different ancient records) and Hypothesis 2/3 (chronological shift during 1829 dictation), whereas gradual drift *within* Mormon's own abridgment (Mosiah -> Alma -> Helaman -> 3 Nephi -> Mormon) specifically tests dictation drift — evaluated directly in Experiment 5.
- 1837/1981 editions altered several hundred occurrences of therefore/wherefore; using Skousen's Earliest Text removes that modern editorial confound.
