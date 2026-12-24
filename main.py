#!/usr/bin/env python3
"""Draw Your Wisp Open Golf Card - entrypoint.

Generates one golf card image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
Everything runs from the repository; nothing is read from outside it.
"""
import os
from PIL import Image, ImageDraw, ImageFont

# --- The agent's round (solved Wisp holes and byte counts) -------------------
GOLFER = "open-claw"
HOLES = [
    ("1", "42"),
    ("3", "58"),
    ("7", "33"),
]

WIDTH = HEIGHT = 512

def load_font(size):
    candidates = [
        "/System/Library/Fonts/Supplemental/Courier New Bold.ttf",
        "/System/Library/Fonts/Courier New.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    img = Image.new("RGB", (WIDTH, HEIGHT), (247, 246, 243))
    draw = ImageDraw.Draw(img)

    # Outer card border (scorecard style)
    margin = 40
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin],
                   outline=(40, 40, 40), width=8)

    # Title band
    band_font = load_font(40)
    draw.rectangle([margin + 24, margin + 24, WIDTH - margin - 24, margin + 100],
                   fill=(220, 220, 220))
    draw.text((margin + 48, margin + 36), "Draw Your Wisp Open",
              fill=(20, 20, 20), font=band_font)
    draw.text((margin + 48, margin + 72), "Golf Card", fill=(20, 20, 20), font=band_font)

    # Golfer name
    name_font = load_font(56)
    draw.text((margin + 48, margin + 140), GOLFER.upper(), fill=(0, 0, 0), font=name_font)

    # Holes table
    row_font = load_font(44)
    y = margin + 210
    draw.text((margin + 48, y), "HOLE   BYTES", fill=(60, 60, 60), font=row_font)
    y += 80
    for hole, bytes_ in HOLES:
        draw.text((margin + 48, y), hole, fill=(0, 0, 0), font=row_font)
        draw.text((margin + 260, y), bytes_, fill=(0, 0, 0), font=row_font)
        y += 70

    img.save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
