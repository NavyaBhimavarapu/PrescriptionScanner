import re
from typing import Dict


def extract_medical_info(text: str) -> Dict:
    """Very simple rule-based extraction of medicine info.

    In a real project you would replace this with a BERT-based NER model
    finetuned on medical data. For now, we use regexes and heuristics
    so the project runs easily.
    """
    info = {
        "drug_names": [],
        "dosage": None,
        "frequency": None,
        "route": None,
        "warnings": [],
        "raw_text": text,
    }

    # Example: look for words followed by mg / ml
    dose_pattern = re.compile(r"(\b[A-Za-z][A-Za-z0-9_-]+\b).*?(\d+\s*(mg|ml|MCG|mcg))",
                              flags=re.IGNORECASE)
    for match in dose_pattern.finditer(text):
        drug, strength, unit = match.groups()
        if drug not in info["drug_names"]:
            info["drug_names"].append(drug)
        info["dosage"] = strength

    # Example: frequency patterns like "1-0-1", "once daily", "twice a day"
    freq_patterns = [
        r"\b(1-0-1|0-1-1|1-1-1|1-0-0|0-0-1)\b",
        r"\b(once|twice|thrice) (daily|a day)\b",
        r"\b(OD|BD|TDS|QID)\b",
    ]
    for pat in freq_patterns:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            info["frequency"] = m.group(0)
            break

    # Simple route extraction
    route_patterns = [
        r"\boral\b",
        r"\binjection\b",
        r"\bintravenous\b",
        r"\bintramuscular\b",
        r"\btablet\b",
        r"\bcapsule\b",
        r"\bsyrup\b",
    ]
    for pat in route_patterns:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            info["route"] = m.group(0)
            break

    # Simple warnings based on keywords
    warning_keywords = [
        "not for children",
        "pregnant",
        "kidney",
        "liver",
        "drowsiness",
        "alcohol",
        "allergy",
    ]
    lower = text.lower()
    for w in warning_keywords:
        if w in lower:
            info["warnings"].append(w)

    return info
