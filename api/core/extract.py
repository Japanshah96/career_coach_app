import re, json, spacy
from pathlib import Path
_nlp = spacy.load("en_core_web_sm")
_SKILLS = json.loads(Path("api/data/skills_ontology.json").read_text())

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()

def extract_skills(text: str) -> list[dict]:
    t = normalize(text)
    found = []
    for s in _SKILLS:
        if any(alias in t for alias in [s["name"].lower(), *[a.lower() for a in s["aliases"]]]):
            found.append({"id": s["id"], "name": s["name"]})
    # Optional: add noun-chunk keywords from spaCy for fuzziness
    return dedupe(found, key="id")

def dedupe(items, key="id"):
    seen, out = set(), []
    for it in items:
        if it[key] not in seen:
            out.append(it); seen.add(it[key])
    return out
