# AI-Powered Medicine Scanner (Multilingual OCR + Handwritten Recognition + Patient-Friendly Simplification)

This is a reference implementation for your project:

> **AI powered medicine scanner – multilingual OCR with handwritten recognition and patient-friendly simplification**

## 1. Features

- Upload prescription or medicine strip image.
- Multilingual OCR using EasyOCR (printed text, some handwritten support).
- Simple rule-based medical information extraction (drug name, dosage, frequency, route, warnings).
- Patient-friendly text simplification.
- Optional translation using `googletrans` (can be replaced by other engines).
- Flask web interface with clean UI.

> Note: The OCR + NLP pipeline is modular. You can later replace rule-based parts with
> BERT/TrOCR/other transformer models for more accuracy.

---

## 2. Setup Instructions

### Step 1 – Create virtual environment

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

### Step 2 – Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

If EasyOCR shows errors on GPU libraries, you can still run it on CPU.

### Step 3 – Run the Flask app

```bash
python app.py
```

Then open your browser at: `http://127.0.0.1:5000/`

---

## 3. Project Structure

```text
medicine_scanner_project/
├── app.py
├── requirements.txt
├── README.md
├── ocr_engine/
│   ├── __init__.py
│   └── ocr.py
├── nlp_engine/
│   ├── __init__.py
│   ├── extract.py
│   ├── simplify.py
│   └── translate.py
├── templates/
│   ├── layout.html
│   ├── index.html
│   └── result.html
├── static/
│   └── css/
│       └── style.css
└── models/
    └── (place model files here if you later add custom models)
```

---

## 4. How the Pipeline Works

1. **Upload Image**: User uploads prescription / medicine image.
2. **OCR**: `ocr_engine/ocr.py` uses EasyOCR to read text.
3. **Information Extraction**: `nlp_engine/extract.py` uses regex-based rules to get:
   - Drug names (approximation)
   - Dosage
   - Frequency
   - Route
   - Warnings (keywords)
4. **Patient-Friendly Simplification**: `nlp_engine/simplify.py` generates simple, clear instructions.
5. **Translation**: `nlp_engine/translate.py` optionally translates the final explanation.
6. **Display**: `templates/result.html` shows:
   - Raw OCR text
   - Extracted structured info
   - Simplified & translated explanation
   - OCR bounding boxes and confidence (for debugging / presentation)

---

## 5. Notes for Your Academic Project

- You can keep this as a **baseline implementation** and in your report explain:
  - How you would extend it with:
    - TrOCR for handwritten recognition (HuggingFace Transformers)
    - BERT/ClinicalBERT for medical entity recognition
    - IndicTrans / MarianMT for offline multilingual translation
  - Limitations of rule-based extraction vs deep learning models.

- For PPT / viva:
  - Show end-to-end demo: upload → OCR → extraction → simplification → translation.
  - Show architecture diagram that matches this folder structure and pipeline.

---

## 6. Common Issues

- **EasyOCR not installed**: Make sure `pip install easyocr` worked without errors.
- **Missing PyTorch**: EasyOCR needs PyTorch. Install it with:
  ```bash
  pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
  ```
  (or follow official PyTorch install instructions).
- **googletrans error**: If translation fails, the app falls back to returning original text with a note.

---

## 7. Customization Ideas

- Add user login and patient history.
- Store scan results in a database (SQLite/PostgreSQL).
- Add voice output of simplified instructions.
- Use a more powerful model for handwritten prescriptions (TrOCR).
- Add confidence thresholds and red warning if OCR confidence is low.

---

Happy building! 🚀
