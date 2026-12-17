"""Draw the README banner, the GitHub social preview and the palette strip.

Usage: python3 make-readme-art.py <out-dir>
Reads the rice's own files from the home folder (wallpaper, logo, pixel font,
theme colors), so re-run it after changing any of them.
"""
import os, sys, tomllib
from PIL import Image, ImageDraw, ImageFilter, ImageFont

H = os.path.expanduser("~")
OUT = sys.argv[1]
WALL = f"{H}/.config/omarchy/themes/berserktheme/backgrounds/wallhaven-m36vq9.jpg"
BRAND = f"{H}/.config/fastfetch/logos/brand-of-sacrifice.png"
PIXEL = f"{H}/.local/share/fonts/pixel/PressStart2P-Regular.ttf"
COLORS = tomllib.load(open(f"{H}/.config/omarchy/themes/berserktheme/colors.toml", "rb"))
BG, RED, AMBER, GREY = COLORS["background"], COLORS["accent"], COLORS["foreground"], COLORS["muted"]

def cover(img, w, h, focus_y=0.42):
    """Scale and crop to fill w x h."""
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (img.width - w) // 2
    y = int((img.height - h) * focus_y)
    return img.crop((x, y, x + w, y + h))

def frame(d, w, h, pad=14):
    """The JRPG double-line frame."""
    d.rectangle((pad, pad, w - pad - 1, h - pad - 1), outline=AMBER, width=3)
    d.rectangle((pad + 8, pad + 8, w - pad - 9, h - pad - 9), outline=AMBER + "73", width=1)

def card(w, h, title_px, sub_px, tag_px):
    base = cover(Image.open(WALL).convert("RGB"), w, h).convert("RGBA")
    # Darken toward the left so the brand and text read clearly.
    shade = Image.new("RGBA", (w, h))
    sd = ImageDraw.Draw(shade)
    for x in range(w):
        a = int(235 - 120 * (x / w))
        sd.line((x, 0, x, h), fill=(12, 0, 0, a))
    base = Image.alpha_composite(base, shade)
    # Brand of Sacrifice with a red glow.
    brand = Image.open(BRAND).convert("RGBA")
    bh = int(h * 0.74)
    brand = brand.resize((round(brand.width * bh / brand.height), bh), Image.LANCZOS)
    bx, by = int(w * 0.07), (h - bh) // 2
    glow = Image.new("RGBA", (w, h))
    glow.paste(Image.new("RGBA", brand.size, RED + "ff"), (bx, by), brand)
    glow = glow.filter(ImageFilter.GaussianBlur(h // 22))
    base = Image.alpha_composite(base, Image.blend(Image.new("RGBA", (w, h)), glow, 0.85))
    base.alpha_composite(brand, (bx, by))
    d = ImageDraw.Draw(base)
    tx = bx + brand.width + int(w * 0.06)
    tf, sf, gf = (ImageFont.truetype(PIXEL, s) for s in (title_px, sub_px, tag_px))
    total = title_px + sub_px + tag_px + title_px * 0.9
    ty = int((h - total) / 2)
    d.text((tx + 5, ty + 5), "BERSERK", font=tf, fill="#3a0000")
    d.text((tx, ty), "BERSERK", font=tf, fill=RED)
    d.text((tx, ty + title_px * 1.45), "a rice for Omarchy", font=sf, fill=AMBER)
    d.text((tx, ty + title_px * 1.45 + sub_px * 2.2), "Hyprland | kitty | chezmoi", font=gf, fill="#b9a8a2")
    frame(d, w, h)
    return base.convert("RGB")

def palette(path):
    names = ["background", "accent", "foreground", "red", "orange", "cyan", "blue",
             "green", "brown", "muted", "bright_green", "bright_cyan"]
    cw, ch, pad = 104, 108, 8
    img = Image.new("RGB", (pad + len(names) * (cw + pad), ch + 2 * pad), BG)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(PIXEL, 9)
    for i, n in enumerate(names):
        x = pad + i * (cw + pad)
        col = COLORS[n]
        d.rectangle((x, pad, x + cw, pad + 70), fill=col, outline="#3b2a2a")
        d.text((x + 4, pad + 80), col.upper(), font=f, fill=AMBER)
        d.text((x + 4, pad + 94), n.replace("bright_", "br.")[:11], font=f, fill="#8c7772")
    img.save(path, optimize=True)

os.makedirs(OUT, exist_ok=True)
card(1280, 360, 64, 22, 16).save(f"{OUT}/banner.png", optimize=True)
card(1280, 640, 88, 30, 22).save(f"{OUT}/social-preview.png", optimize=True)
palette(f"{OUT}/palette.png")
print("done")
