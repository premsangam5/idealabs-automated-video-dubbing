
import os
import glob
import yt_dlp


def download_video(url):
    os.makedirs("downloads", exist_ok=True)

    # Remove old downloaded files
    for file in glob.glob("downloads/input_video.*"):
        if os.path.isfile(file):
            os.remove(file)

    options = {
        "format": "best",
        "outtmpl": "downloads/input_video.%(ext)s",
        "noplaylist": True,
        "overwrites": True,
        "retries": 10,
        "fragment_retries": 10,
        "extractor_retries": 5,
        "merge_output_format": "mp4",
        "quiet": False
    }

    print("Downloading YouTube video...")

    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
        filepath = ydl.prepare_filename(info)

    if not os.path.exists(filepath):
        # Check for merged MP4
        filepath = "downloads/input_video.mp4"

    if not os.path.exists(filepath):
        raise FileNotFoundError("Downloaded video not found.")

    print("\nDownload successful!")
    print("Title:", info.get("title"))
    print("Duration:", round(info.get("duration", 0) / 60, 2), "minutes")
    print("File:", filepath)

    return filepath


if __name__ == "__main__":
    url = input("Enter YouTube URL: ").strip()
    download_video(url)
