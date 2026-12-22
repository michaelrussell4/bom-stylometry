# Experiment 5: Orthogonal Internal Segmentation — Claimed Narrator vs. Dictation Window vs. Genre

## 1. Exact Dataset & Preprocessing State
```json
{
  "primary_bom": "Skousen Earliest Text (pure-metadata blocks ~1,800 words)",
  "narrators_retained": "All claimed narrators with >= 4 blocks (Isaiah excluded after KJV alignment check)",
  "distance_metric": "Burrows' Cosine Delta (MFW-150 & Char 4-grams)",
  "decomposition": "Gower-centered partial R^2 (unique variance controlling for the other two factors)"
}
```

## 2. Control-Group Sanity Check
```json
{
  "federalist_multi_author": {
    "r2": 0.0941,
    "pseudo_f": 3.481,
    "p": 0.002,
    "silhouette": 0.0257,
    "k_groups": 3,
    "n_chunks": 70,
    "class_counts": {
      "fed_hamilton": 52,
      "fed_jay": 3,
      "fed_madison": 15
    }
  },
  "bleak_house_single_author_multivoice": {
    "r2": 0.1405,
    "pseudo_f": 28.617,
    "p": 0.002,
    "silhouette": 0.1263,
    "k_groups": 2,
    "n_chunks": 177,
    "class_counts": {
      "bleak_house_esther": 101,
      "bleak_house_omniscient": 76
    }
  },
  "twain_single_author_archaic_shift": {
    "r2": 0.1034,
    "pseudo_f": 19.377,
    "p": 0.002,
    "silhouette": 0.0985,
    "k_groups": 2,
    "n_chunks": 170,
    "class_counts": {
      "twain_modern": 135,
      "twain_archaic_pastiche": 35
    }
  }
}
```

## 3. Primary Results
```json
{
  "raw": {
    "n_blocks": 63,
    "narrator_counts": {
      "Mormon": 25,
      "Alma": 13,
      "Nephi": 10,
      "Moroni": 6,
      "God": 5,
      "Jacob": 4
    },
    "window_counts": {
      "W1_Mosiah": 2,
      "W2_Alma": 26,
      "W3_Helaman_3Nephi": 7,
      "W4_4Nephi_Mormon": 5,
      "W5_Ether_Moroni": 8,
      "W6_SmallPlates_WoM": 15
    },
    "genre_counts": {
      "narrative": 28,
      "sermon_discourse": 17,
      "war_narrative": 14,
      "prophetic_vision": 2,
      "epistle": 1,
      "biblical_quotation": 1
    },
    "marginal_permanova_mfw150": {
      "claimed_narrator": {
        "r2": 0.3298,
        "pseudo_f": 5.609,
        "p": 0.002,
        "silhouette": 0.0367,
        "k_groups": 6
      },
      "dictation_window": {
        "r2": 0.2465,
        "pseudo_f": 3.73,
        "p": 0.002,
        "silhouette": 0.0118,
        "k_groups": 6
      },
      "genre": {
        "r2": 0.3313,
        "pseudo_f": 5.648,
        "p": 0.002,
        "silhouette": 0.0197,
        "k_groups": 6
      }
    },
    "unique_partial_r2_mfw150": {
      "narrator_given_window_and_genre": 0.0765,
      "window_given_narrator_and_genre": 0.0847,
      "genre_given_narrator_and_window": 0.0819
    },
    "unique_partial_r2_char4": {
      "narrator_given_window_and_genre": 0.0698,
      "window_given_narrator_and_genre": 0.0813,
      "genre_given_narrator_and_window": 0.0784
    },
    "within_mormon_dictation_drift": {
      "r2": 0.4125,
      "pseudo_f": 3.511,
      "p": 0.002,
      "silhouette": 0.1059,
      "k_groups": 5,
      "n_blocks": 25,
      "windows": {
        "W1_Mosiah": 2,
        "W2_Alma": 10,
        "W3_Helaman_3Nephi": 6,
        "W4_4Nephi_Mormon": 5,
        "W5_Ether_Moroni": 2
      }
    },
    "within_window_narrator_separation": {
      "W2_Alma": {
        "r2": 0.4218,
        "pseudo_f": 15.322,
        "p": 0.002,
        "silhouette": 0.3357,
        "k_groups": 2,
        "n_blocks": 23,
        "pair": [
          "Alma",
          "Mormon"
        ],
        "counts": {
          "Mormon": 10,
          "Alma": 13
        }
      },
      "W6_SmallPlates_WoM": {
        "r2": 0.1342,
        "pseudo_f": 1.86,
        "p": 0.058,
        "silhouette": 0.0582,
        "k_groups": 2,
        "n_blocks": 14,
        "pair": [
          "Nephi",
          "Jacob"
        ],
        "counts": {
          "Nephi": 10,
          "Jacob": 4
        }
      }
    }
  },
  "controlled": {
    "n_blocks": 61,
    "narrator_counts": {
      "Mormon": 24,
      "Alma": 13,
      "Nephi": 10,
      "Moroni": 6,
      "God": 4,
      "Jacob": 4
    },
    "window_counts": {
      "W1_Mosiah": 2,
      "W2_Alma": 26,
      "W3_Helaman_3Nephi": 7,
      "W4_4Nephi_Mormon": 4,
      "W5_Ether_Moroni": 8,
      "W6_SmallPlates_WoM": 14
    },
    "genre_counts": {
      "narrative": 28,
      "sermon_discourse": 17,
      "war_narrative": 13,
      "prophetic_vision": 2,
      "epistle": 1
    },
    "marginal_permanova_mfw150": {
      "claimed_narrator": {
        "r2": 0.3385,
        "pseudo_f": 5.629,
        "p": 0.002,
        "silhouette": 0.0424,
        "k_groups": 6
      },
      "dictation_window": {
        "r2": 0.2436,
        "pseudo_f": 3.542,
        "p": 0.002,
        "silhouette": 0.007,
        "k_groups": 6
      },
      "genre": {
        "r2": 0.3045,
        "pseudo_f": 6.131,
        "p": 0.002,
        "silhouette": 0.018,
        "k_groups": 5
      }
    },
    "unique_partial_r2_mfw150": {
      "narrator_given_window_and_genre": 0.0835,
      "window_given_narrator_and_genre": 0.0908,
      "genre_given_narrator_and_window": 0.0889
    },
    "unique_partial_r2_char4": {
      "narrator_given_window_and_genre": 0.0821,
      "window_given_narrator_and_genre": 0.0863,
      "genre_given_narrator_and_window": 0.0867
    },
    "within_mormon_dictation_drift": {
      "r2": 0.3816,
      "pseudo_f": 2.931,
      "p": 0.002,
      "silhouette": 0.0717,
      "k_groups": 5,
      "n_blocks": 24,
      "windows": {
        "W1_Mosiah": 2,
        "W2_Alma": 10,
        "W3_Helaman_3Nephi": 6,
        "W4_4Nephi_Mormon": 4,
        "W5_Ether_Moroni": 2
      }
    },
    "within_window_narrator_separation": {
      "W2_Alma": {
        "r2": 0.3864,
        "pseudo_f": 13.224,
        "p": 0.002,
        "silhouette": 0.3074,
        "k_groups": 2,
        "n_blocks": 23,
        "pair": [
          "Alma",
          "Mormon"
        ],
        "counts": {
          "Mormon": 10,
          "Alma": 13
        }
      },
      "W6_SmallPlates_WoM": {
        "r2": 0.131,
        "pseudo_f": 1.809,
        "p": 0.046,
        "silhouette": 0.0538,
        "k_groups": 2,
        "n_blocks": 14,
        "pair": [
          "Nephi",
          "Jacob"
        ],
        "counts": {
          "Nephi": 10,
          "Jacob": 4
        }
      }
    }
  }
}
```

## 4. Falsification & Confounders
- HIGH-IMPORTANCE BENCHMARK: Even a single author switching narrators (Dickens's Bleak House) or adopting archaic pastiche (Twain's Prince & Pauper vs Tom Sawyer) produces substantial PERMANOVA R^2 and Silhouette separation — so internal separation alone NEVER proves multiple biological authors without comparing magnitude & genre-controlled residual R^2.
- Within-window narrator separation (e.g. Alma vs. Mormon in W2) still co-varies with sermon_discourse vs. narrative genre, which is why partial R^2 controlling for genre is essential.
- Within-Mormon drift across W1..W4 separates chronological dictation drift from the Large/Small plates boundary, though Mormon's abridgment sources (e.g., Zeniff, Alma, Helaman) could also introduce source-text shifts.
