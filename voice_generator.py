
import os
import asyncio
import edge_tts

async def generate_one_voice(text, output_path):
    voice = "hi-IN-MadhurNeural"

    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)

async def generate_voice(segments):
    print("Generating Hindi voice...")

    os.makedirs("outputs/audio", exist_ok=True)
    audio_files = []

    for index, segment in enumerate(segments):
        output_path = f"outputs/audio/segment_{index}.mp3"

        if not os.path.exists(output_path) or os.path.getsize(output_path) == 0:
            await generate_one_voice(segment["text"], output_path)
            print(f"Generated {index + 1}/{len(segments)}")
        else:
            print(f"Already exists {index + 1}/{len(segments)}")

        audio_files.append(output_path)

    print("Hindi voice generation completed!")
    return audio_files

if __name__ == "__main__":
    sample = [{"text": "नमस्ते, मेरा नाम प्रेम है।"}]
    asyncio.run(generate_voice(sample))
