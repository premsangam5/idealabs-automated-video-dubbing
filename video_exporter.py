
import os
import subprocess

def export_video(video_path, audio_path, output_path="outputs/final_dubbed.mp4"):
    os.makedirs("outputs", exist_ok=True)

    command = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-i", audio_path,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        output_path
    ]

    print("Creating final dubbed video...")
    subprocess.run(command, check=True)

    print("Final video saved:", output_path)
    return output_path
