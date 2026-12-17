
import os
import json
from faster_whisper import WhisperModel

def transcribe_video(video_path):
    print("Loading Whisper AI model...")

    model = WhisperModel("base", device="cpu", compute_type="int8")
    print("Transcribing video...")

    segments, info = model.transcribe(video_path, beam_size=5)
    results = []

    for segment in segments:
        text = segment.text.strip()
        if text:
            results.append({
                "start": segment.start,
                "end": segment.end,
                "text": text
            })
            print(f"[{segment.start:.2f}s] {text}")

    os.makedirs("outputs", exist_ok=True)

    with open("outputs/transcript.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    with open("outputs/transcript.txt", "w", encoding="utf-8") as f:
        for item in results:
            f.write(item["text"] + "\n")

    print("Transcription completed!")
    print("Detected language:", info.language)
    print("Saved transcript.json")

    return results
