#!/usr/bin/env python3
"""French versions of the theme's label images.

The Digio theme ships small pixel-art labels with English words baked in
(`status.png`, `watching.png`, `likes.png`, `dislikes.png`, `hobbies.png`,
`recent-work.png`). The theme itself is a Git submodule and must not be edited,
so this script rebuilds French equivalents into `static/`, where files win over
the theme's copies. The pictograms are cropped out of the originals so the
drawing stays byte-for-byte the theme's; only the words are redrawn with the
digi pixel font.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
THEME = os.path.join(ROOT, "themes", "digio-theme", "static")
OUT = os.path.join(ROOT, "static")

FONT_CANDIDATES = [
    os.path.join(HERE, "digi.ttf"),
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

WHITE = (255, 255, 255, 255)
BG = (17, 17, 17, 255)  # the theme's label images sit on their own #111 box
GAP = 5  # blank rows between the pictogram and the word
INK = 60  # luminance above which a pixel counts as ink


def crisp(img):
    r, g, b, a = img.split()
    a = a.point(lambda v: 255 if v > 96 else 0)
    return Image.merge("RGBA", (r, g, b, a))


def render(text, size):
    font = ImageFont.truetype(FONT, size)
    tmp = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
    box = ImageDraw.Draw(tmp).textbbox((0, 0), text, font=font)
    tmp = Image.new("RGBA", (box[2] + 4, box[3] + 6), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((2, 2), text, font=font, fill=WHITE)
    return crisp(tmp)


def bands(img):
    """Contiguous ranges of inked rows — splits the word from the pictogram.

    The theme's labels are opaque #111 boxes, so "inked" means bright, not
    non-transparent.
    """
    grey = img.convert("L").load()
    w, h = img.size
    out, start = [], None
    for y in range(h):
        filled = any(grey[x, y] > INK for x in range(w))
        if filled and start is None:
            start = y
        elif not filled and start is not None:
            out.append((start, y - 1))
            start = None
    if start is not None:
        out.append((start, h - 1))
    return out


def fit_size(text, target_height):
    """Pick the digi font size whose rendering is closest to target_height."""
    best = min(range(6, 26), key=lambda s: abs(render(text, s).height - target_height))
    return best


def rebuild(src_name, word, picture_first, out_name=None, size=None):
    """Word + pictogram in the theme's own arrangement."""
    src = Image.open(os.path.join(THEME, src_name)).convert("RGBA")
    parts = bands(src)

    if len(parts) < 2:
        raise SystemExit(f"{src_name}: expected a word and a pictogram, got {parts}")

    pic_range = parts[0] if picture_first else parts[-1]
    word_ranges = parts[1:] if picture_first else parts[:-1]
    word_h = sum(y1 - y0 + 1 for y0, y1 in word_ranges) + GAP * (len(word_ranges) - 1)

    pic = src.crop((0, pic_range[0], src.width, pic_range[1] + 1))
    text = render(word, size or fit_size(word, word_h))

    w = max(pic.width, text.width)
    h = text.height + GAP + pic.height
    canvas = Image.new("RGBA", (w, h), BG)

    if picture_first:
        canvas.alpha_composite(text, ((w - text.width) // 2, 0))
        canvas.alpha_composite(pic, ((w - pic.width) // 2, text.height + GAP))
    else:
        canvas.alpha_composite(pic, ((w - pic.width) // 2, 0))
        canvas.alpha_composite(text, ((w - text.width) // 2, pic.height + GAP))

    path = os.path.join(OUT, out_name or src_name)
    canvas.save(path)
    print(f"{src_name:16} -> {os.path.basename(path):16} {word!r:16} {w}x{h}")
    return path


def build_recent_work(word="derniers articles"):
    """The badge above the recent-post cards, redrawn word-only + sparkles."""
    text = render(word, 10)
    w, h = text.width + 24, text.height + 12
    canvas = Image.new("RGBA", (w, h), BG)
    d = ImageDraw.Draw(canvas)
    for cx, cy, r in ((7, h // 2, 3), (w - 8, h // 2, 3)):
        for i in range(1, r + 1):
            d.point((cx - i, cy), fill=WHITE)
            d.point((cx + i, cy), fill=WHITE)
            d.point((cx, cy - i), fill=WHITE)
            d.point((cx, cy + i), fill=WHITE)
        d.point((cx, cy), fill=WHITE)
    canvas.alpha_composite(text, (12, 6))
    path = os.path.join(OUT, "recent-work.png")
    canvas.save(path)
    print(f"{'recent-work.png':16} -> {'recent-work.png':16} {word!r:16} {w}x{h}")
    return path


if __name__ == "__main__":
    rebuild("status.png", "statut", picture_first=False)
    rebuild("watching.png", "en ce moment", picture_first=False)
    # The three cards on the `moi` page: picture on top, word underneath.
    rebuild("likes.png", "j'aime", picture_first=True)
    rebuild("dislikes.png", "j'aime pas", picture_first=True)
    rebuild("hobbies.png", "passe-temps", picture_first=True)
    build_recent_work()
