from typing import Dict


def simplify_instructions(raw_text: str, info: Dict) -> str:
    """Convert raw medical text into patient-friendly language.

    This is a rule-based simplifier. You can later replace it with a
    transformer model fine-tuned for simplification if you want.
    """
    lines = []

    drug_part = " and ".join(info.get("drug_names") or [])
    if drug_part:
        lines.append(f"Medicine name: {drug_part}.")
    else:
        lines.append("Medicine name: (not clearly detected).")

    if info.get("dosage"):
        lines.append(f"Strength: {info['dosage']} per dose.")
    else:
        lines.append("Strength: not clearly detected. Please verify on the strip.")

    if info.get("frequency"):
        freq = info["frequency"].lower()
        simplified_freq = freq
        replacements = {
            "od": "once a day",
            "bd": "two times a day",
            "tds": "three times a day",
            "qid": "four times a day",
            "once daily": "once a day",
            "twice a day": "two times a day",
            "thrice a day": "three times a day",
        }
        for k, v in replacements.items():
            if k in simplified_freq:
                simplified_freq = simplified_freq.replace(k, v)

        lines.append(f"How often to take: {simplified_freq}.")
    else:
        lines.append("How often to take: not clearly detected. Follow doctor instructions.")

    if info.get("route"):
        route = info["route"].lower()
        if "tablet" in route or "capsule" in route or "oral" in route:
            route_sentence = "Take this medicine by mouth with water."
        elif "syrup" in route:
            route_sentence = "Take this medicine by mouth using a measuring spoon or cup."
        elif "injection" in route:
            route_sentence = "This medicine should be given as an injection by a trained person."
        else:
            route_sentence = f"Route of administration: {info['route']}."
        lines.append(route_sentence)
    else:
        lines.append("How to take: not clearly detected. Ask your doctor or pharmacist.")

    if info.get("warnings"):
        warning_sentence = "Important warnings: " + "; ".join(info["warnings"]) + "."
        lines.append(warning_sentence)
    else:
        lines.append(
            "General advice: Do not share this medicine with others. Inform your doctor "
            "if you are pregnant, breastfeeding, or have kidney or liver problems."
        )

    lines.append(
        "This explanation is a helper only. Always follow your doctor's instructions on the prescription."
    )

    return " ".join(lines)
