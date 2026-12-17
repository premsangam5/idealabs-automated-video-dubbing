
import os
import json
import asyncio

from transcriber import transcribe_video
from translator import translate_segments
from voice_generator import generate_voice
from audio_combiner import combine_audio
from video_exporter import export_video

def main():
    video_path = "downloads/input_video.mp4"
    transcript_path = "outputs/transcript.json"

    if not os.path.exists(video_path):
        print("Video not found!")
        return

    try:
        print("\nSTEP 1: Transcription")

        if os.path.exists(transcript_path):
            with open(transcript_path, "r", encoding="utf-8") as f:
                segments = json.load(f)
            print("Existing timestamped transcript loaded.")
        else:
            segments = transcribe_video(video_path)

        if not segments:
            print("No speech detected!")
            return

        print("\nSTEP 2: Hindi Translation")
        translated_segments = translate_segments(segments)

        print("\nSTEP 3: Voice Generation")
        audio_files = asyncio.run(generate_voice(translated_segments))

        print("\nSTEP 4: Combining Audio")
        combined_audio = combine_audio(audio_files, translated_segments)

        print("\nSTEP 5: Exporting Video")
        final_video = export_video(video_path, combined_audio)

        print("\nDUBBING COMPLETED SUCCESSFULLY!")
        print("Final video:", final_video)

    except Exception as error:
        print("PROCESSING FAILED:", error)

if __name__ == "__main__":
    main()
