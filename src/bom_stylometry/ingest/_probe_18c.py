"""Quick 5-second probe of Evans/ECCO XML date tag and SWC speech table columns."""
import json, zipfile, requests, re
from pathlib import Path
from bs4 import BeautifulSoup

# 1. SWC zip exact speech/speaker schema
with zipfile.ZipFile("data/external/standard_works_corpus/scripture-json.zip") as z:
    names = sorted(z.namelist())
    print("=== SWC TABLES (25..57) ===")
    print(names[25:])
    for nm in ("speech.json", "verse.json", "chapter.json", "book.json"):
        if nm in names:
            arr = json.loads(z.read(nm).decode("utf-8"))
            print(f"  {nm}: len={len(arr)}, keys={list(arr[0].keys()) if arr else []}")
            if arr:
                print("   row0:", str(arr[0])[:220])
    # Check any utterance/speaker/person/attribution table
    for nm in names:
        if any(k in nm for k in ("utter", "quote", "author", "speaker", "participant", "segment", "speech")):
            arr = json.loads(z.read(nm).decode("utf-8"))
            print(f"  *{nm}: len={len(arr)}, row0={str(arr[0])[:220] if arr else 'EMPTY'}")

# 2. One Evans-TCP XML header
print("\n=== EVANS N00001.xml ===")
r = requests.get("https://raw.githubusercontent.com/Text-Creation-Partnership/Evans-TCP/master/evans/XML/xml-200404/N00001.xml", timeout=15)
print("status:", r.status_code, "len:", len(r.content))
soup = BeautifulSoup(r.content[:8000], "lxml-xml")
print("dates:", [d.get_text(" ", strip=True) for d in soup.find_all("date")][:8])
print("body_tag:", "<body>" in r.text.lower() or "<BODY>" in r.text)
print("head snippet:", r.text[:400].replace("\n", " "))
