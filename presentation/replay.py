"""Create an accelerated, explicitly labeled text replay with Pillow and FFmpeg."""
import argparse
import json
from pathlib import Path
import subprocess
from textwrap import wrap
from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--font", default="/System/Library/Fonts/Supplemental/Courier New.ttf")
args = parser.parse_args()
messages = json.loads(args.source.read_text())
mint, white, gray = "#83E9C3", "#F4F5EE", "#B7C9D7"
fonts = {s: ImageFont.truetype(args.font, s) for s in [20, 24, 36]}
with subprocess.Popen(["ffmpeg", "-n", "-loglevel", "error", "-f", "rawvideo", "-pixel_format",
                       "rgb24", "-video_size", "1280x720", "-framerate", "1/4", "-i", "-",
                       "-vf", "fps=24", "-c:v", "libx264", "-preset", "fast", "-crf", "19",
                       "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(args.output)],
                      stdin=subprocess.PIPE) as process:
    for i, m in enumerate(messages, 1):
        frame = Image.new("RGB", (1280, 720), "#0C1C28")
        d = ImageDraw.Draw(frame)
        def line(y, text, size, color):
            d.text((62,y), text, fill=color, font=fonts[size])
        line(38, "AI FACTORY   /   BAND TEXT REPLAY   /   PRACTICE EXCERPTS", 20, mint)
        line(99, m["sender"] + "  >  " + ", ".join(m["to"]), 36, white)
        line(157, m["utc"][:19].replace("T", " ") + " UTC", 20, gray)
        lines = [seg for raw in m["text"].splitlines() for seg in wrap(raw, 79)]
        for j, seg in enumerate(lines[:11]):
            line(230 + j*32, seg, 24, mint if "STATUS:" in seg else white)
        if len(lines)>11:
            line(585, "[excerpt continues in the text export]", 20, gray)
        line(635, f"Message {i:02} / {len(messages):02}     Accelerated replay from saved messages", 20, gray)
        d.rectangle((62,684,1218,690), fill="#304451")
        d.rectangle((62,684,62+1156*i/len(messages),690), fill=mint)
        process.stdin.write(frame.tobytes())
if process.returncode:
    raise SystemExit(process.returncode)
