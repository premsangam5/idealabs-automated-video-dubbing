
import os
import json
import argostranslate.translate

CACHE_FILE = "outputs/translation_cache.json"

def translate_segments(segments, target_language="hi"):
    print("Translating English to Hindi offline...")

    os.makedirs("outputs", exist_ok=True)

    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            cache = json.load(f)
    else:
        cache = {}

    translated_segments = []

    for index, segment in enumerate(segments):
        key = str(index)

        if key in cache:
            result = cache[key]
        else:
            hindi_text = argostranslate.translate.translate(
                segment["text"], "en", "hi"
            )

            result = {
                "start": segment["start"],
                "end": segment["end"],
                "text": hindi_text
            }

            cache[key] = result

            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(cache, f, ensure_ascii=False, indent=2)

        translated_segments.append(result)
        print(f"Translated {index + 1}/{len(segments)}")

    print("Translation completed!")
    return translated_segments
