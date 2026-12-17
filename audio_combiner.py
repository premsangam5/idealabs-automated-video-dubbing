
import os
from pydub import AudioSegment
from pydub.effects import speedup


def change_speed(audio, target_duration):
    """Fit generated speech into its available time slot."""

    current_duration = len(audio)

    if current_duration <= target_duration:
        return audio

    speed_ratio = current_duration / target_duration

    # Avoid unnatural extreme speed changes.
    if speed_ratio > 1.35:
        print(
            "Warning: Speech is longer than its available slot. "
            "Keeping natural speech speed."
        )
        return audio

    new_frame_rate = int(audio.frame_rate * speed_ratio)

    adjusted = audio._spawn(
        audio.raw_data,
        overrides={"frame_rate": new_frame_rate}
    )

    return adjusted.set_frame_rate(audio.frame_rate)


def combine_audio(
    audio_files,
    segments,
    output_path="outputs/combined_hindi.mp3"
):
    print("Combining Hindi audio segments...")

    os.makedirs("outputs", exist_ok=True)

    combined = AudioSegment.silent(duration=0)

    for index, audio_file in enumerate(audio_files):

        voice = AudioSegment.from_file(audio_file)

        start_time = int(segments[index]["start"] * 1000)

        if index + 1 < len(segments):
            next_start = int(
                segments[index + 1]["start"] * 1000
            )
        else:
            next_start = start_time + len(voice)

        available_duration = next_start - start_time

        if available_duration > 0:
            voice = change_speed(
                voice,
                available_duration
            )

        required_length = start_time + len(voice)

        if len(combined) < required_length:
            combined += AudioSegment.silent(
                duration=required_length - len(combined)
            )

        combined = combined.overlay(
            voice,
            position=start_time
        )

        print(f"Added segment {index + 1}/{len(audio_files)}")

    combined.export(output_path, format="mp3")

    print("Combined audio saved:", output_path)

    return output_path
