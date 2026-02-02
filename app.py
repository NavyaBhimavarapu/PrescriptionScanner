from flask import Flask, render_template, request, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename
from ocr_engine.ocr import run_ocr
from nlp_engine.extract import extract_medical_info
from nlp_engine.simplify import simplify_instructions
from nlp_engine.translate import translate_text

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app = Flask(__name__)
app.config["SECRET_KEY"] = "change_this_secret_key"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    if "image" not in request.files:
        flash("No file part in request.")
        return redirect(url_for("index"))

    file = request.files["image"]
    if file.filename == "":
        flash("No file selected.")
        return redirect(url_for("index"))

    target_lang = request.form.get("language", "en")

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        try:
            # 1. Run OCR (printed + handwritten)
            raw_text, ocr_details = run_ocr(filepath)

            # 2. Extract structured medical info
            info = extract_medical_info(raw_text)

            # 3. Simplify for patient
            simplified = simplify_instructions(raw_text, info)

            # 4. Translate if needed
            translated = translate_text(simplified, target_lang)

            return render_template(
                "result.html",
                image_filename=filename,
                raw_text=raw_text,
                ocr_details=ocr_details,
                info=info,
                simplified=simplified,
                translated=translated,
                target_lang=target_lang,
            )

        except Exception as e:
            flash(f"Error while processing image: {e}")
            return redirect(url_for("index"))

    flash("Invalid file type. Please upload a PNG or JPG image.")
    return redirect(url_for("index"))


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    # For development, serve uploaded files
    from flask import send_from_directory
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)


if __name__ == "__main__":
    app.run(debug=True)
