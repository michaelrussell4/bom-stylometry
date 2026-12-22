"""OCR cleaning pipeline and error-rate estimator for 18th/19th-century scans.

Enforces Hard Data Hygiene Rule #6:
- Unicode ligature expansion and long-s (ſ -> s) normalization
- Running-header and standalone page-number line removal
- End-of-line hyphenation repair
- Dictionary-verified legacy OCR 'f' -> 's' long-s repair
- Per-document OOV/OCR anomaly rate logging
"""
from collections import Counter
import json
import re
import unicodedata
from pathlib import Path

from bom_stylometry.constants import KJV_NT_JSON, KJV_OT_JSON

# Common English core words + historical EME/19th-c. forms (always loaded even before lexicon build)
_CORE_ENGLISH_WORDS = {
    "the", "and", "that", "have", "for", "not", "with", "you", "this", "but", "his", "from",
    "they", "say", "her", "she", "will", "one", "all", "would", "there", "their", "what",
    "out", "about", "who", "get", "which", "when", "make", "can", "like", "time", "just",
    "him", "know", "take", "people", "into", "year", "your", "good", "some", "could", "them",
    "see", "other", "than", "then", "now", "look", "only", "come", "its", "over", "think",
    "also", "back", "after", "use", "two", "how", "our", "work", "first", "well", "way",
    "even", "new", "want", "because", "any", "these", "give", "day", "most", "shall", "should",
    "said", "saith", "was", "were", "been", "being", "hath", "has", "had", "doth", "does",
    "did", "done", "are", "art", "wert", "wilt", "shalt", "may", "might", "must", "unto",
    "upon", "into", "wherefore", "therefore", "nevertheless", "notwithstanding", "behold",
    "verily", "thus", "such", "same", "self", "these", "those", "himself", "herself",
    "themselves", "ourselves", "yourselves", "myself", "thyself", "whosoever", "whatsoever",
    "whichsoever", "whence", "thence", "hence", "thereof", "whereof", "herein", "therein",
    "wherein", "hereby", "thereby", "whereby", "hereafter", "thereafter", "heretofore",
    "between", "among", "amongst", "against", "without", "within", "through", "throughout",
    "towards", "toward", "before", "behind", "above", "below", "under", "across", "around",
    "still", "stand", "stood", "state", "states", "great", "little", "large", "small",
    "long", "short", "high", "low", "old", "young", "last", "next", "same", "both", "each",
    "every", "either", "neither", "much", "many", "more", "less", "least", "very", "such",
    "here", "there", "where", "ever", "never", "always", "often", "sometimes", "again",
    "once", "twice", "soon", "yet", "already", "since", "until", "till", "while", "whilst",
    "though", "although", "unless", "except", "save", "lest", "whether", "nor", "neither",
    "god", "lord", "christ", "jesus", "spirit", "holy", "heaven", "earth", "world", "house",
    "israel", "church", "faith", "truth", "word", "words", "book", "law", "laws", "sin",
    "sins", "soul", "souls", "heart", "hearts", "hand", "hands", "head", "eyes", "voice",
    "king", "kings", "prince", "people", "nation", "nations", "city", "land", "sea", "water",
    "fire", "light", "darkness", "night", "morning", "evening", "year", "years", "month",
    "week", "hours", "hour", "life", "death", "dead", "live", "living", "lives", "power",
    "glory", "grace", "mercy", "peace", "justice", "judgment", "right", "rights", "wrong",
    "good", "evil", "wicked", "righteous", "wisdom", "knowledge", "reason", "mind", "body",
    "flesh", "blood", "bone", "bones", "son", "sons", "daughter", "father", "mother",
    "brother", "brethren", "sister", "wife", "husband", "child", "children", "man", "men",
    "woman", "women", "person", "persons", "friend", "friends", "enemy", "enemies", "war",
    "wars", "battle", "army", "armies", "soldier", "soldiers", "sword", "shield", "ship",
    "ships", "nation", "country", "state", "government", "public", "private", "general",
    "special", "certain", "common", "present", "past", "future", "second", "third", "fourth",
    "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "hundred", "thousand", "million",
    "subject", "objects", "object", "matter", "manner", "means", "order", "place", "places",
    "part", "parts", "whole", "side", "end", "ends", "point", "case", "cases", "fact",
    "cause", "causes", "effect", "effects", "sense", "form", "forms", "kind", "kinds",
    "sort", "name", "names", "number", "numbers", "history", "nature", "system", "society",
    "human", "american", "america", "england", "english", "british", "france", "french",
    "united", "congress", "president", "liberty", "freedom", "independent", "independence",
    "constitution", "religion", "religious", "christian", "scripture", "scriptures", "bible",
    "gospel", "covenant", "promise", "promises", "prophet", "prophets", "apostle", "apostles",
    "elder", "elders", "bishop", "priest", "priests", "temple", "altar", "sacrifice", "prayer",
    "pray", "prayed", "praise", "speak", "spake", "spoke", "spoken", "say", "saying", "tell",
    "told", "hear", "heard", "hearing", "listen", "call", "called", "write", "wrote", "written",
    "read", "send", "sent", "bring", "brought", "take", "took", "taken", "give", "gave", "given",
    "keep", "kept", "hold", "held", "leave", "left", "turn", "turned", "pass", "passed", "passing",
    "close", "closed", "open", "opened", "first", "second", "best", "worst", "last", "lost",
    "most", "post", "cast", "fast", "vast", "just", "dust", "lust", "trust", "rust", "must",
    "rest", "west", "east", "test", "nest", "chest", "blessed", "cursed", "raised", "praised",
    "pleased", "ceased", "increased", "decreased", "released", "expressed", "oppressed",
    "possessed", "confessed", "addressed", "suppressed", "distressed", "witness", "witnesses",
    "goodness", "righteousness", "wickedness", "darkness", "happiness", "business", "greatness",
    "weakness", "sickness", "kindness", "boldness", "gladness", "sadness", "madness", "likeness",
    "substance", "distance", "instance", "existence", "assistance", "resistance", "circumstance",
    "circumstances", "consist", "consists", "consistent", "system", "sister", "sisters",
    "master", "masters", "minister", "ministers", "register", "sinister", "ancestor", "ancestors",
    "season", "seasons", "prison", "prisoner", "prisoners", "poison", "lesson", "lessons",
    "blossom", "bosom", "custom", "customs", "wisdom", "kingdom", "kingdoms", "seldom",
    "himself", "herself", "itself", "myself", "thyself", "yourself", "ourselves", "themselves",
    "suppose", "supposed", "purpose", "purposes", "expose", "exposed", "impose", "dispose",
    "compose", "oppose", "opposed", "propose", "proposed", "choose", "chose", "chosen",
    "whose", "those", "these", "arise", "arose", "rise", "risen", "rose", "wise", "likewise",
    "otherwise", "desire", "desired", "desires", "beside", "besides", "inside", "outside",
    "reside", "preside", "possess", "possessed", "possession", "bless", "blessing", "blessings",
    "address", "congress", "progress", "success", "excess", "access", "process", "express",
    "confess", "profess", "oppress", "suppress", "distress", "impress", "depress", "repent",
    "repentance", "deliver", "delivered", "deliverance", "command", "commanded", "commandment",
    "commandments", "understand", "understanding", "understood", "remember", "remembered",
    "consider", "considered", "continue", "continued", "receive", "received", "believe",
    "believed", "believing", "destroy", "destroyed", "destruction", "establish", "established",
    "publish", "published", "accomplish", "accomplished", "finish", "finished", "perish",
    "perished", "punish", "punished", "punishment", "banish", "flourish", "nourish", "cherish",
    "astonish", "astonished", "distinguish", "extinguish", "diminish", "admonish", "witness",
}

_HYPHEN_EOL_RE = re.compile(r"([A-Za-z]{2,})-\s*\r?\n\s*([a-z]{2,})")
_PAGE_MARKER_RE = re.compile(
    r"^\s*(?:page\s+\d+|p\.\s*\d+|\[\s*\d+\s*\]|\d{1,4}|[ivxlcdm]{1,7}\.?)\s*$",
    re.IGNORECASE,
)
_IA_NOISE_RE = re.compile(
    r"The text on this page is estimated to be only [\d.]+% accurate",
    re.IGNORECASE,
)
_ALL_CAPS_HEADER_RE = re.compile(r"^[A-Z0-9 .,'\"&\-:;()\[\]]{3,70}$")


def build_reference_lexicon(extra_texts: list[str] | None = None) -> set[str]:
    """Build a reliable English + historical lexicon from KJV 1769 + core list (+ optional clean texts)."""
    lex: set[str] = set(_CORE_ENGLISH_WORDS)
    word_re = re.compile(r"[a-z]+")

    for path in (KJV_OT_JSON, KJV_NT_JSON):
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            for book in data.get("books", []):
                for ch in book.get("chapters", []):
                    for v in ch.get("verses", []):
                        for w in word_re.findall(v.get("text", "").lower()):
                            lex.add(w)

    if extra_texts:
        counts: Counter[str] = Counter()
        for t in extra_texts:
            counts.update(word_re.findall(t.lower()))
        # Add tokens seen >= 3 times across clean texts to avoid learning OCR junk
        for w, c in counts.items():
            if c >= 3:
                lex.add(w)

    # Expand common morphological suffixes for high-precision OCR error checks
    suffixes_to_strip = ("ing", "ed", "es", "s", "ly", "er", "est", "eth", "ness", "ment", "tion")
    base = set(lex)
    for w in base:
        if len(w) >= 5:
            for suf in suffixes_to_strip:
                if w.endswith(suf) and len(w) - len(suf) >= 3:
                    lex.add(w[: -len(suf)])
    return lex


def _repair_legacy_long_s_word(word: str, lexicon: set[str]) -> tuple[str, bool]:
    """Replace OCR-misread 'f' with 's' ONLY when word is OOV and candidate is in lexicon."""
    low = word.lower()
    if "f" not in low or len(low) < 2 or low in lexicon:
        return word, False

    # Try replacing all 'f' -> 's' first (handles fhall -> shall, fword -> sword, felf -> self)
    # Wait: 'felf' -> 'sels' fails, so try combinations for up to 3 'f' positions.
    f_positions = [i for i, ch in enumerate(low) if ch == "f"]
    if len(f_positions) > 3:
        cand = low.replace("f", "s")
        if cand in lexicon:
            return _preserve_case(word, cand), True
        return word, False

    # Check single and multi replacements (preferring replacing initial/medial f's)
    from itertools import product

    best = None
    for mask in product((True, False), repeat=len(f_positions)):
        if not any(mask):
            continue
        chars = list(low)
        for pos, repl in zip(f_positions, mask):
            if repl:
                chars[pos] = "s"
        cand = "".join(chars)
        if cand in lexicon:
            # Prefer fewer replacements only if ambiguous; otherwise accept first valid
            best = cand
            break

    if best is not None:
        return _preserve_case(word, best), True
    return word, False


def _preserve_case(orig: str, repl_lower: str) -> str:
    if orig.isupper():
        return repl_lower.upper()
    if orig[0].isupper():
        return repl_lower[0].upper() + repl_lower[1:]
    return repl_lower


def clean_ocr_text(
    raw_text: str,
    lexicon: set[str] | None = None,
    strip_headers: bool = True,
) -> tuple[str, dict]:
    """Apply full OCR cleanup pipeline and return (cleaned_text, audit_metrics)."""
    if lexicon is None:
        lexicon = build_reference_lexicon()

    text = raw_text or ""

    # 1. Unicode ligature expansion & long-s normalization
    unicode_long_s_count = text.count("ſ")
    text = (
        text.replace("ﬁ", "fi")
        .replace("ﬂ", "fl")
        .replace("ﬀ", "ff")
        .replace("ﬃ", "ffi")
        .replace("ﬄ", "ffl")
        .replace("ſ", "s")
        .replace("æ", "ae")
        .replace("œ", "oe")
        .replace("Æ", "Ae")
        .replace("Œ", "Oe")
    )
    text = unicodedata.normalize("NFKC", text)

    # 2. Strip Internet Archive accuracy disclaimers & running headers/page numbers
    lines = text.splitlines()
    kept_lines: list[str] = []
    removed_header_lines = 0
    for line in lines:
        s = line.strip()
        if not s:
            kept_lines.append("")
            continue
        if _IA_NOISE_RE.search(s):
            removed_header_lines += 1
            continue
        if strip_headers and _PAGE_MARKER_RE.match(s):
            removed_header_lines += 1
            continue
        if strip_headers and _ALL_CAPS_HEADER_RE.match(s) and len(s.split()) <= 6:
            # Remove obvious short running headers containing page digits or book banners
            if any(ch.isdigit() for ch in s) and len(s) < 55:
                removed_header_lines += 1
                continue
        kept_lines.append(line)
    text = "\n".join(kept_lines)

    # 3. End-of-line hyphenation repair
    hyphen_repairs = 0

    def _join_hyphen(m: re.Match) -> str:
        nonlocal hyphen_repairs
        hyphen_repairs += 1
        return m.group(1) + m.group(2)

    text = _HYPHEN_EOL_RE.sub(_join_hyphen, text)

    # 4. Dictionary-verified legacy OCR f -> s long-s repair
    f_to_s_repairs = 0

    def _fix_word(m: re.Match) -> str:
        nonlocal f_to_s_repairs
        w = m.group(0)
        fixed, changed = _repair_legacy_long_s_word(w, lexicon)
        if changed:
            f_to_s_repairs += 1
        return fixed

    text = re.sub(r"[A-Za-z]+", _fix_word, text)

    # 5. Estimate OCR error rate (OOV fraction for tokens len >= 3)
    tokens_all = re.findall(r"[a-z]+", text.lower())
    check_tokens = [t for t in tokens_all if len(t) >= 3]
    oov_count = sum(1 for t in check_tokens if t not in lexicon)
    # Note: Even clean prose has ~1-3% proper nouns / rare words outside KJV+core;
    # we record raw oov_rate so relative comparisons and high-noise quarantines are transparent.
    oov_rate = (oov_count / len(check_tokens)) if check_tokens else 1.0

    # Collapse excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text).strip()

    metrics = {
        "unicode_long_s_normalized": unicode_long_s_count,
        "legacy_f_to_s_repairs": f_to_s_repairs,
        "hyphen_eol_repairs": hyphen_repairs,
        "removed_header_lines": removed_header_lines,
        "total_alpha_tokens": len(tokens_all),
        "checked_tokens_len3plus": len(check_tokens),
        "oov_count": oov_count,
        "oov_rate": round(oov_rate, 5),
    }
    return text, metrics
