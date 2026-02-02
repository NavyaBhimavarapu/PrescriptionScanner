import os
from typing import Tuple, List, Dict

from PIL import Image


def _run_easyocr(image_path: str, languages: List[str]):
    """Try to run EasyOCR if installed."""
    try:
        import easyocr
    except ImportError as e:
        raise RuntimeError(
            "EasyOCR is not installed. Please run 'pip install easyocr' "
            "or check requirements.txt."
        ) from e

    reader = easyocr.Reader(languages, gpu=False)
    results = reader.readtext(image_path, detail=1)
    return results


def run_ocr(image_path: str, languages: List[str] = None) -> Tuple[str, List[Dict]]:
    """Run OCR on the given image.

    Returns:
        raw_text: concatenated text from OCR
        ocr_details: list of dicts with bounding box and text
    """
    if languages is None:
        languages = ["en"]

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Open the image once to validate it
    Image.open(image_path).convert("RGB")

    results = _run_easyocr(image_path, languages=languages)

    raw_lines = []
    details = []
    for bbox, text, conf in results:
        raw_lines.append(text)
        details.append(
    {
        "bbox": [[int(x), int(y)] for x, y in bbox],  # ✅ convert numpy → python
        "text": text,
        "confidence": float(conf),
    }
)


    raw_text = "\n".join(raw_lines)
    return raw_text, details
