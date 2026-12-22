"""Global protocol constants and safety guards for bom-stylometry.

Enforces the six non-negotiable data hygiene constraints across the codebase.
"""
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
EXTERNAL_DIR = DATA_DIR / "external"
PROCESSED_DIR = DATA_DIR / "processed"
PROCESSED_TEXTS_DIR = PROCESSED_DIR / "texts"
DERIVED_DIR = DATA_DIR / "derived"
RESULTS_DIR = ROOT_DIR / "results"
SITE_DATA_DIR = ROOT_DIR / "site" / "src" / "data"

# Primary Book of Mormon text: 1830 First Edition (BYU OpenScripture)
BOM_1830_DIR = RAW_DIR / "repos" / "bom-historical-editions" / "editions" / "1830"
# BANNED Book of Mormon editions (modern grammatical standardizations)
BANNED_BOM_PATTERNS = (
    "lds-standard-works/book-of-mormon.json",
    "bom-historical-editions/editions/1981",
    "bom-historical-editions/editions/2013",
    "bom-historical-editions/editions/1920",
    "bom-historical-editions/editions/1879",
    "bom-historical-editions/editions/1837",
    "bom-historical-editions/editions/1840",
    "bom-historical-editions/editions/1841",
)

# Clean 1769 Blayney KJV (OT + NT)
KJV_OT_JSON = RAW_DIR / "repos" / "lds-standard-works" / "old-testament.json"
KJV_NT_JSON = RAW_DIR / "repos" / "lds-standard-works" / "new-testament.json"
DC_JSON = RAW_DIR / "repos" / "lds-standard-works" / "doctrine-and-covenants.json"
WORDTREE_PB_DIR = RAW_DIR / "repos" / "books" / "pseudo_biblical"

# Canonical Book of Mormon book order vs. 1829 Mosiah-priority dictation order
BOM_CANONICAL_BOOKS = [
    ("1-nephi", "1 Nephi"),
    ("2-nephi", "2 Nephi"),
    ("jacob", "Jacob"),
    ("enos", "Enos"),
    ("jarom", "Jarom"),
    ("omni", "Omni"),
    ("words-of-mormon", "Words of Mormon"),
    ("mosiah", "Mosiah"),
    ("alma", "Alma"),
    ("helaman", "Helaman"),
    ("3-nephi", "3 Nephi"),
    ("4-nephi", "4 Nephi"),
    ("mormon", "Mormon"),
    ("ether", "Ether"),
    ("moroni", "Moroni"),
]

# 1829 Dictation chronology (Mosiah Priority, Metcalfe 1993 / Skousen)
BOM_DICTATION_BOOKS = [
    ("mosiah", "Mosiah", "W1_Mosiah"),
    ("alma", "Alma", "W2_Alma"),
    ("helaman", "Helaman", "W3_Helaman_3Nephi"),
    ("3-nephi", "3 Nephi", "W3_Helaman_3Nephi"),
    ("4-nephi", "4 Nephi", "W4_4Nephi_Mormon"),
    ("mormon", "Mormon", "W4_4Nephi_Mormon"),
    ("ether", "Ether", "W5_Ether_Moroni"),
    ("moroni", "Moroni", "W5_Ether_Moroni"),
    ("1-nephi", "1 Nephi", "W6_SmallPlates_WoM"),
    ("2-nephi", "2 Nephi", "W6_SmallPlates_WoM"),
    ("jacob", "Jacob", "W6_SmallPlates_WoM"),
    ("enos", "Enos", "W6_SmallPlates_WoM"),
    ("jarom", "Jarom", "W6_SmallPlates_WoM"),
    ("omni", "Omni", "W6_SmallPlates_WoM"),
    ("words-of-mormon", "Words of Mormon", "W6_SmallPlates_WoM"),
]

DICTATION_WINDOW_ORDER = [
    "W1_Mosiah",
    "W2_Alma",
    "W3_Helaman_3Nephi",
    "W4_4Nephi_Mormon",
    "W5_Ether_Moroni",
    "W6_SmallPlates_WoM",
]

OCR_QUARANTINE_THRESHOLD = 0.05  # >5% OOV anomaly rate -> quarantine from primary


def assert_not_banned_bom(path: str | Path) -> None:
    """Guard preventing accidental ingestion of post-1830 standardized LDS BoM texts."""
    norm = str(path).replace("\\", "/").lower()
    for pat in BANNED_BOM_PATTERNS:
        if pat.lower() in norm:
            raise ValueError(
                f"HYGIENE VIOLATION: Attempted to use banned post-1830 BoM edition: {path}"
            )
