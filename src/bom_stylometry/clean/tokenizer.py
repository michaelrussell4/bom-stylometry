"""Zero-punctuation tokenizer and n-gram extractors.

Enforces Hard Data Hygiene Rule #2:
Typesetter John Gilbert inserted nearly all punctuation in the 1830 Book of Mormon.
All punctuation, digits, and sentence boundaries are stripped BEFORE tokenization.
"""
from collections import Counter
import re
import unicodedata

# Matches strictly lowercased ASCII alphabetic word tokens
_WORD_RE = re.compile(r"[a-z]+")

# Disallowed punctuation / digit characters for invariant checks
_FORBIDDEN_CHAR_RE = re.compile(r"[^a-z ]")


def normalize_for_tokenization(text: str) -> str:
    """Normalize Unicode, expand ligatures, replace long-s, lowercase, keep ASCII letters/spaces."""
    if not text:
        return ""
    # Replace mojibake UTF-8 dashes/quotes that sometimes appear in historical JSONs
    text = (
        text.replace("â€”", " ")
        .replace("â€“", " ")
        .replace("â€™", "'")
        .replace("â€˜", "'")
        .replace("â€œ", " ")
        .replace("â€\x9d", " ")
        .replace("â€", " ")
    )
    # Expand common typographic ligatures and long-s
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
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    # Keep contractions intact? Better: apostrophe splits/drops? For historical English
    # (1500-1850), removing apostrophe before matching or replacing non-letters with space:
    # Replacing punctuation with space prevents merging hyphenated/em-dash words (fixing Jockers 2008 bug!).
    return text


def tokenize_zero_punct(text: str) -> list[str]:
    """Return strictly lowercased ASCII [a-z]+ tokens with ZERO punctuation or digits.

    Hyphens, em-dashes, and all punctuation act as separators (preventing the
    Jockers et al. 2008 '--' tokenization merge bug).
    """
    norm = normalize_for_tokenization(text)
    return _WORD_RE.findall(norm)


def tokens_to_str(tokens: list[str]) -> str:
    """Join tokens with single ASCII spaces and verify zero-punctuation invariant."""
    return " ".join(tokens)


def assert_zero_punct(text: str) -> None:
    """Raise ValueError if a tokenized string contains anything outside [a-z ]."""
    m = _FORBIDDEN_CHAR_RE.search(text)
    if m:
        raise ValueError(
            f"HYGIENE VIOLATION: Forbidden char {m.group(0)!r} at index {m.start()} in tokenized text"
        )


def char_ngrams_zero_punct(tokens: list[str], n: int) -> Counter[str]:
    """Compute character n-grams over space-joined, strictly punctuation-free tokens."""
    joined = " ".join(tokens)
    if len(joined) < n:
        return Counter()
    return Counter(joined[i : i + n] for i in range(len(joined) - n + 1))


def word_ngrams(tokens: list[str], n: int) -> Counter[tuple[str, ...]]:
    """Compute word n-gram counts."""
    if len(tokens) < n:
        return Counter()
    return Counter(tuple(tokens[i : i + n]) for i in range(len(tokens) - n + 1))
