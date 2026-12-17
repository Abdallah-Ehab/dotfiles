#!/usr/bin/env python3
"""Split a sprite (GIF or PNG) into PNG frames for kitty's graphics protocol.

Usage: rpg-frames.py <sprite> <out-dir>
Writes <out-dir>/0.png, 1.png, ... and <out-dir>/durations (one ms value per frame).
Used by rpg-sprites.sh, which caches the result in ~/.cache/rpg-sprites/.

Sprites without real transparency (a solid black backdrop) get that backdrop
keyed out: near-black pixels connected to the image border become transparent,
so dark areas inside the character stay opaque.
"""
import os
import sys

from PIL import Image, ImageChops, ImageSequence

KEY_THRESHOLD = 8  # luminance 0-255; border-connected pixels at or below this are background


def key_black_backdrop(frame):
    w, h = frame.size
    lum = frame.convert("L").load()
    mask = Image.new("L", (w, h), 0)
    mk = mask.load()
    stack = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    while stack:
        x, y = stack.pop()
        if mk[x, y] or lum[x, y] > KEY_THRESHOLD:
            continue
        mk[x, y] = 255
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not mk[nx, ny]:
                stack.append((nx, ny))
    frame.putalpha(ImageChops.subtract(frame.getchannel("A"), mask))
    return frame


src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
im = Image.open(src)
durations = []
for i, frame in enumerate(ImageSequence.Iterator(im)):
    rgba = frame.convert("RGBA")
    if rgba.getchannel("A").getextrema()[0] == 255:  # fully opaque: no real transparency
        rgba = key_black_backdrop(rgba)
    rgba.save(os.path.join(out, f"{i}.png"))
    durations.append(str(max(20, int(frame.info.get("duration", im.info.get("duration", 100)) or 100))))
with open(os.path.join(out, "durations"), "w") as f:
    f.write("\n".join(durations) + "\n")
