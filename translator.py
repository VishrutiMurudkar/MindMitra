from deep_translator import GoogleTranslator


def translate_to_english(text):
    try:
        translated = GoogleTranslator(source="auto", target="en").translate(text)
        return translated
    except:
        return text


def translate_text(text, target_lang="en"):
    try:
        translated = GoogleTranslator(source="auto", target=target_lang).translate(text)
        return translated
    except:
        return text