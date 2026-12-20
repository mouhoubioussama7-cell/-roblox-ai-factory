
import os
import json
import asyncio
from pathlib import Path

import edge_tts
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

W, H = 1080, 1920
OUTPUT = Path("output")
TEMP = OUTPUT / "temp"

OUTPUT.mkdir(exist_ok=True)
TEMP.mkdir(exist_ok=True)

def get_font(size):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def make_scene(scene, index, title):
    img = Image.new("RGB", (W, H), (35, 65, 110))
    draw = ImageDraw.Draw(img)

    # Background
    draw.rectangle((0, 1050, W, H), fill=(45, 125, 75))
    draw.rectangle((0, 0, W, 1050), fill=(55, 105, 165))

    # Block-style Roblox-inspired characters
    x = 260
    y = 620

    draw.rectangle((x, y, x+220, y+220), fill=(245, 190, 130))
    draw.rectangle((x-25, y+220, x+245, y+620), fill=(40, 100, 220))
    draw.rectangle((x-90, y+250, x-25, y+540), fill=(245, 190, 130))
    draw.rectangle((x+245, y+250, x+310, y+540), fill=(245, 190, 130))
    draw.rectangle((x+5, y+620, x+95, y+850), fill=(30, 30, 50))
    draw.rectangle((x+125, y+620, x+215, y+850), fill=(30, 30, 50))

    # Face
    draw.ellipse((x+45, y+85, x+75, y+115), fill="black")
    draw.ellipse((x+145, y+85, x+175, y+115), fill="black")
    draw.arc((x+75, y+110, x+155, y+175), 0, 180, fill="black", width=8)

    # Scene number and title
    draw.text((60, 90), f"SCENE {index}", font=get_font(55), fill="white")
    draw.text((60, 190), title[:45], font=get_font(42), fill="yellow")

    # Visual description
    visual = scene.get("visual", "")
    draw.rounded_rectangle((45, 1250, 1035, 1430), radius=35,
                           fill=(15, 20, 35))
    draw.text((80, 1290), visual[:110], font=get_font(32), fill="white")

    # Dialogue subtitle
    dialogue = scene.get("dialogue", "")
    draw.rounded_rectangle((45, 1500, 1035, 1810), radius=35,
                           fill=(10, 10, 20))
    words = dialogue.split()
    lines = []
    line = ""

    for word in words:
        test = (line + " " + word).strip()
        if draw.textbbox((0, 0), test, font=get_font(43))[2] < 900:
            line = test
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)

    for i, text in enumerate(lines[:5]):
        draw.text((80, 1540 + i*55), text,
                  font=get_font(43), fill="yellow")

    path = TEMP / f"scene_{index}.png"
    img.save(path)
    return path

async def create_voice(text, path):
    voice = edge_tts.Communicate(
        text=text,
        voice="en-US-GuyNeural",
        rate="+5%"
    )
    await voice.save(str(path))

def main():
    with open(OUTPUT / "story.json", encoding="utf-8") as f:
        story = json.load(f)

    clips = []

    for i, scene in enumerate(story["scenes"], start=1):
        print(f"Creating scene {i}...")

        dialogue = scene.get("dialogue", "Let's go!")
        image_path = make_scene(scene, i, story.get("title", "Roblox Story"))
        audio_path = TEMP / f"voice_{i}.mp3"

        asyncio.run(create_voice(dialogue, audio_path))

        audio = AudioFileClip(str(audio_path))
        clip = (
            ImageClip(str(image_path))
            .with_duration(audio.duration)
            .with_audio(audio)
        )
        clips.append(clip)

    final = concatenate_videoclips(clips, method="compose")

    video_path = OUTPUT / "roblox_short.mp4"

    final.write_videofile(
        str(video_path),
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    final.close()
    for clip in clips:
        clip.close()

    print("VIDEO CREATED:", video_path)

if __name__ == "__main__":
    main()
    
