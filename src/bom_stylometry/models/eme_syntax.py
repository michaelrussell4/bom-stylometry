"""Early Modern English (EME) targeted syntactic diagnostics.

Extracts strictly zero-punctuation syntactic indicators directly from ASCII token streams:
1. Personal relative pronouns: who/whom/whose vs. which vs. that following human/personal
   antecedents (reproducing Carmack 2021 framework with auditable hit table).
2. Affirmative declarative periphrastic 'did + V' (excluding questions/negations/emphatics
   as cleanly as possible without punctuation).
3. Finite 'cause' complements ('cause(d|th) ... that ...') vs. infinitival 'cause ... to'.
4. Archaic verbal morphology (-eth / -est / hath / doth / saith / spake / ye / thee / thou).
"""
from __future__ import annotations

from collections import Counter
import re
from typing import Any

# Human/personal singular & plural antecedents (core high-precision set)
PERSONAL_ANTECEDENTS = {
    "man", "men", "woman", "women", "person", "persons", "people", "peoples",
    "child", "children", "son", "sons", "daughter", "daughters", "father", "fathers",
    "mother", "mothers", "brother", "brothers", "brethren", "sister", "sisters",
    "wife", "wives", "husband", "husbands", "friend", "friends", "enemy", "enemies",
    "neighbor", "neighbors", "neighbour", "neighbours", "stranger", "strangers",
    "king", "kings", "queen", "queens", "prince", "princes", "ruler", "rulers",
    "judge", "judges", "captain", "captains", "soldier", "soldiers", "warrior", "warriors",
    "prophet", "prophets", "priest", "priests", "apostle", "apostles", "elder", "elders",
    "servant", "servants", "master", "masters", "lord", "god", "christ", "jesus", "messiah",
    "savior", "saviour", "redeemer", "creator", "maker", "shepherd", "disciples", "disciple",
    "saint", "saints", "angel", "angels", "devil", "satan", "wicked", "righteous",
    "poor", "rich", "righteous", "multitude", "multitudes", "believer", "believers",
    "gentile", "gentiles", "jew", "jews", "israel", "israelite", "israelites", "nephite",
    "nephites", "lamanite", "lamanites", "jaredite", "jaredites", "he", "him", "she", "her",
    "they", "them", "those", "one", "ones", "every", "any", "no", "none", "all",
    "member", "members", "citizen", "citizens", "author", "writer", "reader", "leader",
    "officer", "officers", "minister", "ministers", "bishop", "witness", "witnesses",
    "sinners", "sinner", "transgressors", "inhabitants", "inhabitant", "heirs", "heir",
    "seed", "posterity", "offspring", "nation", "nations", "tribe", "tribes",
    "nephi", "lehi", "alma", "mormon", "moroni", "mosiah", "helaman", "amulek", "jacob",
    "isaiah", "moses", "abraham", "david", "paul", "peter", "john", "adam", "noah", "ether",
    "zeniff", "limhi", "benjamin", "pahoran", "teancum", "coriantumr", "shiz", "gideon",
    "washington", "jefferson", "napoleon", "hamilton", "madison", "andrew", "george",
}

# Unambiguous human-referring antecedents (tighter subset for sensitivity check!)
STRICT_PERSONAL_ANTECEDENTS = {
    "man", "men", "woman", "women", "person", "persons", "child", "children",
    "son", "sons", "daughter", "daughters", "father", "fathers", "mother", "mothers",
    "brother", "brothers", "brethren", "sister", "sisters", "wife", "husband",
    "friend", "friends", "enemy", "enemies", "king", "kings", "prince", "princes",
    "prophet", "prophets", "priest", "priests", "apostle", "apostles", "servant", "servants",
    "master", "masters", "lord", "god", "christ", "jesus", "angel", "angels",
    "disciple", "disciples", "saint", "saints", "judge", "judges", "captain", "captains",
    "soldier", "soldiers", "sinner", "sinners", "inhabitant", "inhabitants",
    "he", "him", "she", "her", "they", "them",
    "nephi", "lehi", "alma", "mormon", "moroni", "mosiah", "helaman", "amulek", "jacob",
    "isaiah", "moses", "abraham", "david", "paul", "peter", "john", "adam", "noah", "ether",
}

_NEG_WORDS = {"not", "no", "never", "neither", "nor", "nothing", "none"}
_AUX_STOP_VERBS = {
    "not", "no", "never", "he", "she", "they", "we", "i", "ye", "you", "thou",
    "it", "this", "that", "there", "also", "even", "now", "then", "so", "too",
    "indeed", "truly", "verily", "all", "both", "his", "her", "their", "my",
    "thy", "our", "your", "the", "a", "an", "in", "on", "at", "to", "for", "of",
    "with", "by", "from", "unto", "upon", "into", "and", "or", "but", "as",
}

_CAUSE_WORDS = {"cause", "caused", "causeth", "causes", "causing"}
_ARCHAIC_VERBS_SET = {"hath", "doth", "saith", "spake", "wast", "wert", "shalt", "wilt", "canst", "mayst", "art"}
_ARCHAIC_PRON_SET = {"thou", "thee", "thy", "thine", "ye"}
_THIRD_ETH_SKIP = {"death", "birth", "earth", "faith", "path", "worth", "truth", "youth", "south", "north", "mouth", "teeth", "breath", "wealth", "health", "both", "with", "hath", "doth", "saith", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "month", "growth", "strength", "length", "width", "depth", "smooth", "cloth", "oath", "wrath", "neath", "beneath"}


def extract_personal_relatives(
    tokens: list[str],
    strict: bool = False,
    collect_examples: int = 0,
    doc_id: str = "",
) -> dict[str, Any]:
    """Count personal relative pronouns: who/whom/whose vs. which vs. that.

    Looks at antecedent token immediately preceding the relative pronoun
    (skipping determiner/noun phrases isn't needed for head noun at i-1; we also
    allow 'of X' skip rarely? No — head noun directly at i-1 keeps precision high).
    """
    ant_set = STRICT_PERSONAL_ANTECEDENTS if strict else PERSONAL_ANTECEDENTS
    counts = {"who_whom_whose": 0, "which": 0, "that": 0}
    examples: list[dict[str, str]] = []
    n = len(tokens)
    for i in range(1, n - 1):
        tok = tokens[i]
        if tok not in ("who", "whom", "whose", "which", "that"):
            continue
        prev = tokens[i - 1]
        if prev not in ant_set:
            continue
        nxt = tokens[i + 1]
        # Filter obvious non-relative uses of 'that' (e.g. 'people that land', 'man that I' -> relative;
        # 'god that he' -> often complementizer after verb; exclude 'man that said' vs 'said that' already excluded by ant_set)
        if tok == "that" and nxt in ("the", "a", "an", "this", "these", "those", "my", "thy", "his", "her", "our", "your", "their", "in", "on", "of", "to", "for", "with", "by", "from"):
            continue
        if tok == "which" and nxt in ("is", "was", "are", "were", "have", "has", "had", "hath", "did", "do", "does", "doth", "shall", "should", "will", "would", "can", "could", "may", "might", "must", "came", "come", "went", "go", "said", "spake", "believed", "believe", "knew", "know", "made", "dwelt", "lived", "had", "ye", "we", "i", "he", "she", "they", "thou"):
            cat = "which"
        elif tok == "which":
            continue
        elif tok in ("who", "whom", "whose"):
            cat = "who_whom_whose"
        else:
            # 'that' followed by likely predicate/verb/subject pronoun
            if nxt in ("is", "was", "are", "were", "have", "has", "had", "hath", "did", "do", "does", "doth", "shall", "should", "will", "would", "can", "could", "may", "might", "must", "came", "come", "went", "go", "said", "spake", "believed", "believe", "knew", "know", "made", "dwelt", "lived", "loved", "love", "hate", "hated", "fear", "feared", "seek", "sought", "keep", "kept", "doeth", "work", "worked", "he", "she", "they", "we", "i", "ye", "thou", "you"):
                cat = "that"
            else:
                continue

        counts[cat] += 1
        if collect_examples and len(examples) < collect_examples:
            lo = max(0, i - 5)
            hi = min(n, i + 6)
            examples.append({
                "doc_id": doc_id,
                "category": cat,
                "antecedent": prev,
                "pronoun": tok,
                "context": " ".join(tokens[lo:hi]),
            })

    total = sum(counts.values())
    return {
        "counts": counts,
        "total": total,
        "shares": {k: (round(v / total, 4) if total else 0.0) for k, v in counts.items()},
        "examples": examples,
    }


def extract_eme_syntax_profile(tokens: list[str]) -> dict[str, Any]:
    """Compute rates per 10,000 words for key Early Modern English syntactic diagnostics."""
    n = len(tokens)
    if n == 0:
        return {"word_count": 0}
    per10k = 10000.0 / n

    # 1. Personal relative pronouns
    pr_broad = extract_personal_relatives(tokens, strict=False)
    pr_strict = extract_personal_relatives(tokens, strict=True)

    # 2. Affirmative declarative periphrastic 'did + V' (exclude 'did not', 'not ... did', etc.)
    did_total = 0
    did_periphrastic = 0
    for i, t in enumerate(tokens):
        if t == "did":
            did_total += 1
            if i + 1 < n and i > 0:
                nxt = tokens[i + 1]
                prev = tokens[i - 1]
                if nxt not in _AUX_STOP_VERBS and prev not in _NEG_WORDS and nxt != "do":
                    did_periphrastic += 1

    # 3. Finite 'cause ... that' vs infinitival 'cause ... to' within 6-token window
    cause_that = 0
    cause_to = 0
    for i, t in enumerate(tokens):
        if t in _CAUSE_WORDS:
            win = tokens[i + 1 : min(n, i + 8)]
            if "that" in win and ("to" not in win or win.index("that") < win.index("to")):
                cause_that += 1
            elif "to" in win:
                cause_to += 1

    # 4. Archaic verbal morphology (-eth, hath/doth/saith/spake, thou/thee/thy/thine/ye)
    eth_verbs = sum(1 for t in tokens if len(t) >= 5 and t.endswith("eth") and t not in _THIRD_ETH_SKIP)
    archaic_verbs = sum(1 for t in tokens if t in _ARCHAIC_VERBS_SET)
    archaic_prons = sum(1 for t in tokens if t in _ARCHAIC_PRON_SET)
    hath_count = sum(1 for t in tokens if t == "hath")
    has_count = sum(1 for t in tokens if t == "has")
    doth_count = sum(1 for t in tokens if t == "doth")
    does_count = sum(1 for t in tokens if t == "does")
    saith_count = sum(1 for t in tokens if t == "saith")
    says_count = sum(1 for t in tokens if t == "says")

    # 5. 'wherefore' vs 'therefore'
    therefore_cnt = sum(1 for t in tokens if t == "therefore")
    wherefore_cnt = sum(1 for t in tokens if t == "wherefore")

    return {
        "word_count": n,
        "personal_relatives_broad": pr_broad["counts"],
        "personal_relatives_broad_total": pr_broad["total"],
        "personal_relatives_broad_which_share": pr_broad["shares"]["which"],
        "personal_relatives_broad_who_share": pr_broad["shares"]["who_whom_whose"],
        "personal_relatives_broad_that_share": pr_broad["shares"]["that"],
        "personal_relatives_strict": pr_strict["counts"],
        "personal_relatives_strict_total": pr_strict["total"],
        "personal_relatives_strict_which_share": pr_strict["shares"]["which"],
        "did_total_per10k": round(did_total * per10k, 2),
        "did_periphrastic_per10k": round(did_periphrastic * per10k, 2),
        "did_periphrastic_count": did_periphrastic,
        "cause_that_count": cause_that,
        "cause_to_count": cause_to,
        "cause_that_share": round(cause_that / (cause_that + cause_to), 4) if (cause_that + cause_to) else None,
        "eth_verbs_per10k": round(eth_verbs * per10k, 2),
        "archaic_aux_per10k": round(archaic_verbs * per10k, 2),
        "archaic_pron_per10k": round(archaic_prons * per10k, 2),
        "hath_vs_has_share": round(hath_count / (hath_count + has_count), 4) if (hath_count + has_count) else None,
        "doth_vs_does_share": round(doth_count / (doth_count + does_count), 4) if (doth_count + does_count) else None,
        "saith_vs_says_share": round(saith_count / (saith_count + says_count), 4) if (saith_count + says_count) else None,
        "wherefore_vs_therefore_share": round(wherefore_cnt / (wherefore_cnt + therefore_cnt), 4) if (wherefore_cnt + therefore_cnt) else None,
    }
