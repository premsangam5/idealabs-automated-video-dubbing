# Automated Video Dubbing System

A Python-based video dubbing application that transcribes English speech, translates it into Hindi, generates Hindi voiceovers, and combines the generated audio with the original video.

## Features

- Download videos from YouTube using yt-dlp.
- Transcribe English speech using Faster-Whisper.
- Preserve speech timestamps in JSON format.
- Translate English text into Hindi using Argos Translate (offline).
- Generate Hindi speech using Edge TTS.
- Combine generated audio segments according to timestamps.
- Export the final dubbed video using FFmpeg.
- Resume voice generation using previously generated audio files.

## Technologies Used

- Python 3.11
- Faster-Whisper
- Argos Translate
- Edge TTS
- FFmpeg
- PyDub
- yt-dlp

## Project Structure

```text
idealabs-dubbing/
│
├── downloads/
│   └── input_video.mp4
│
├── outputs/
│   ├── audio/
│   ├── transcript.txt
│   ├── transcript.json
│   ├── translation_cache.json
│   ├── combined_hindi.mp3
│   └── final_dubbed.mp4
│
├── downloader.py
├── transcriber.py
├── translator.py
├── voice_generator.py
├── audio_combiner.py
├── video_exporter.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd idealabs-dubbing
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

FFmpeg must also be installed and available in the system PATH.

### 4. Install the English-to-Hindi translation model

```bash
python -c "import argostranslate.package; p=next(x for x in argostranslate.package.get_available_packages() if x.from_code=='en' and x.to_code=='hi'); f=p.download(); argostranslate.package.install_from_path(f)"
```

## How to Run

Place the input video at:

```text
downloads/input_video.mp4
```

Run:

```bash
python main.py
```

The system performs transcription, translation, voice generation, audio combination, and video export.

## Output

The final dubbed video is saved at:

```text
outputs/final_dubbed.mp4
```

Generated Hindi audio is saved in:

```text
outputs/audio/
```

## Testing

- Tested with a BBC Learning English video titled "Will robots take our jobs?"
- Video duration: approximately 30