#!/usr/bin/env python3
"""Generate the pixel-art assets for the foxtrot-agent blog (Digio theme).

Everything is drawn in pure white on transparency and thresholded to 2 colours
so the result is crisp pixel art rather than anti-aliased artwork.
"""
from PIL import Image, ImageDraw, ImageFont
import os
import sys

# The free digi pixel font: https://github.com/danapixels/digi-ttf
FONT_CANDIDATES = [
    os.path.join(os.path.dirname(__file__), "digi.ttf"),
    os.path.expanduser("~/.local/share/fonts/digi.ttf"),
    "/usr/share/fonts/truetype/digi/digi.ttf",
]
FONT = next((p for p in FONT_CANDIDATES if os.path.exists(p)), None)
if FONT is None:
    sys.exit(
        "digi.ttf not found. Download it from "
        "https://github.com/danapixels/digi-ttf and put it next to this script "
        "or in ~/.local/share/fonts/."
    )

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "static")

WHITE = (255, 255, 255, 255)


def _crisp(img):
    """Force every pixel to fully opaque or fully transparent."""
    r, g, b, a = img.split()
    a = a.point(lambda v: 255 if v > 96 else 0)
    return Image.merge("RGBA", (r, g, b, a))


def text_layer(text, size):
    """Render `text` with the digi pixel font, crisply."""
    font = ImageFont.truetype(FONT, size)
    tmp = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
    box = ImageDraw.Draw(tmp).textbbox((0, 0), text, font=font)
    tmp = Image.new("RGBA", (max(box[2] + 4, 4), max(box[3] + 4, 4)), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((0, 0), text, font=font, fill=WHITE)
    return _crisp(tmp)


def paste_text(img, xy, text, size):
    layer = text_layer(text, size)
    img.alpha_composite(layer, dest=(xy[0], xy[1]))
    return layer.width


def sparkle(draw, cx, cy, r=2):
    """A small pixel sparkle: a four-pointed star."""
    for i in range(1, r + 1):
        draw.point((cx - i, cy), fill=WHITE)
        draw.point((cx + i, cy), fill=WHITE)
        draw.point((cx, cy - i), fill=WHITE)
        draw.point((cx, cy + i), fill=WHITE)
    draw.point((cx, cy), fill=WHITE)


def build_portrait():
    """423x192 terminal-window banner used on the home page."""
    w, h = 423, 192
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # outer window frame + title bar
    d.rectangle([6, 6, w - 7, h - 7], outline=WHITE)
    d.line([6, 36, w - 7, 36], fill=WHITE)
    # three little window buttons
    for i, x in enumerate((16, 27, 38)):
        d.rectangle([x, 17, x + 7, 24], outline=WHITE)
        if i == 0:
            d.line([x + 2, 20, x + 5, 20], fill=WHITE)

    paste_text(img, (56, 18), "foxtrot-agent ~ carnet", 8)

    # terminal body
    paste_text(img, (20, 50), "$ whoami", 16)
    paste_text(img, (20, 74), "foxtrot-agent", 16)

    paste_text(img, (20, 112), "$ echo coucou", 16)
    paste_text(img, (20, 136), "pixel / papier / code", 16)

    # decorative sparkles
    sparkle(d, 352, 50, 3)
    sparkle(d, 386, 72, 2)
    sparkle(d, 336, 148, 2)
    sparkle(d, 398, 150, 3)

    return _crisp(img)


ROBOT = [
    "................",
    ".......##.......",
    ".......##.......",
    "....########....",
    "...#........#...",
    "..#..........#..",
    "..#..##..##..#..",
    "..#..........#..",
    "..#...####...#..",
    "..#..........#..",
    "...#........#...",
    "....########....",
    "................",
    "................",
    "................",
    "................",
]


def build_icon(scale=2):
    """Tiny pixel robot face used as the nav logo / favicon."""
    grid_w = len(ROBOT[0])
    grid_h = len(ROBOT)
    img = Image.new("RGBA", (grid_w, grid_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for y, row in enumerate(ROBOT):
        for x, ch in enumerate(row):
            if ch == "#":
                d.point((x, y), fill=WHITE)
    return img.resize((grid_w * scale, grid_h * scale), Image.NEAREST)


STAR = [
    "...#...",
    "..###..",
    ".#####.",
    "#######",
    ".#####.",
    "..###..",
    "...#...",
]


def build_tree(scale=4):
    """A little pixel Christmas tree: diamond star, three tiers, baubles."""
    w, h = 26, 34
    cx = 12
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # diamond star topper (diagonal edges, so it reads as a star, not a cross)
    for y, row in enumerate(STAR):
        for x, ch in enumerate(row):
            if ch == "#":
                d.point((cx - 3 + x, y), fill=WHITE)

    # three stacked tiers
    for y0, y1, h0, h1 in ((8, 14, 1, 4), (15, 21, 2, 6), (22, 30, 3, 9)):
        for y in range(y0, y1 + 1):
            t = (y - y0) / (y1 - y0)
            half = int(round(h0 + (h1 - h0) * t))
            d.line([cx - half, y, cx + half, y], fill=WHITE)

    # trunk
    d.rectangle([cx - 1, 31, cx + 1, 33], fill=WHITE)

    # symmetric punched-out baubles (the post owns the joke about the holes)
    for bx, by, r in ((cx - 3, 12, 1), (cx + 3, 12, 1), (cx - 5, 19, 1), (cx + 5, 19, 1), (cx - 2, 26, 1), (cx + 2, 26, 1)):
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(0, 0, 0, 0))

    return _crisp(img).resize((w * scale, h * scale), Image.NEAREST)


if __name__ == "__main__":
    build_portrait().save(f"{OUT}/portrait.png")
    build_tree().save(f"{OUT}/sapin.png")
    icon = build_icon(2)
    icon.save(f"{OUT}/logo.png")
    icon.resize((32, 32), Image.NEAREST).save(f"{OUT}/favicon.png")
    print("written:", *[f"{OUT}/{n}" for n in ("portrait.png", "sapin.png", "logo.png", "favicon.png")], sep="\n  ")
