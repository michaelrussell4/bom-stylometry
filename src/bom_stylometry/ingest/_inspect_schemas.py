"""Quick diagnostic to inspect SWC scripture-json.zip and Jockers bom.xml schemas."""
import json
import zipfile
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup

zpath = Path("data/external/standard_works_corpus/scripture-json.zip")
if zpath.exists():
    with zipfile.ZipFile(zpath) as z:
        names = z.namelist()
        print("=== SWC ZIP (total:", len(names), ") ===")
        for n in names[:25]:
            print(" ", n)
        # Inspect a sample BoM file if present
        cand = [n for n in names if "nephi" in n.lower() or "bom" in n.lower() or "mormon" in n.lower()]
        print("  BoM-like:", cand[:10])
        if cand:
            obj = json.loads(z.read(cand[0]).decode("utf-8"))
            if isinstance(obj, dict):
                print("  sample dict keys:", list(obj.keys())[:15])
                for k, v in list(obj.items())[:3]:
                    print(f"    {k}: {str(v)[:180]}")
            elif isinstance(obj, list):
                print("  sample list len:", len(obj), "item0:", str(obj[0])[:240])

xml_path = Path("data/external/jockers_2008/bom.xml")
if xml_path.exists():
    print("\n=== JOCKERS bom.xml ===")
    soup = BeautifulSoup(xml_path.read_bytes(), "lxml-xml")
    books = soup.find_all("book")
    print("  total <book> elements:", len(books))
    cnt = Counter()
    yrs = {}
    for b in books:
        a = (b.find("author").get_text(strip=True) if b.find("author") else "?").strip()
        y = (b.find("year").get_text(strip=True) if b.find("year") else "?").strip()
        cnt[a] += 1
        yrs.setdefault(a, set()).add(y)
    for a, c in cnt.most_common():
        print(f"  {a:20s} | docs={c:3d} | years={sorted(yrs[a])[:8]}")
