def translate_text(text: str, target_lang: str = "en") -> str:
    """Translate text to target_lang.

    For simplicity and offline use, this function does a very basic
    "fake" translation unless you install an external library like
    googletrans or deep-translator.

    You can replace the implementation with a real translation API.
    """
    target_lang = (target_lang or "en").lower()

    if target_lang in ("en", "english"):
        return text

    # Try googletrans if installed
    try:
        from googletrans import Translator  # type: ignore

        translator = Translator()
        result = translator.translate(text, dest=target_lang)
        return result.text
    except Exception:
        # Fallback: return tagged text so user sees that translation is not real
        return f"[Translation to {target_lang} not configured. Original text:]\n{text}"
