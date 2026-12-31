"""
M-MHC — design tokens & drawing helpers.
Shared by the slide builder and the motion engine.

Hard rule of this production: NO SCALE ANIMATION. This module exposes translation,
opacity, clipping and rotation only. Nothing here resizes artwork over time.
"""
from __future__ import annotations

import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONTS = os.path.join(ROOT, "01-assets", "fonts")
IMAGES = os.path.join(ROOT, "01-assets", "images")
SLIDES = os.path.join(ROOT, "03-slides")
OUTPUT = os.path.join(ROOT, "05-output")
AUDIO = os.path.join(ROOT, "01-assets", "audio", "narration")

W, H = 1920, 1080
FPS = 24

# ---------------------------------------------------------------- palette
INDIGO      = (11, 20, 48)
INDIGO_SOFT = (20, 42, 92)
NAVY_LINE   = (38, 58, 104)
TEAL        = (0, 194, 178)
TEAL_DEEP   = (0, 132, 124)
AMBER       = (255, 176, 59)
AMBER_DEEP  = (214, 138, 26)
CORAL       = (255, 107, 107)
LAVENDER    = (142, 155, 255)
IVORY       = (244, 247, 251)
GRAPHITE    = (18, 24, 43)
WHITE       = (255, 255, 255)
MUTED       = (168, 182, 209)

CREDIT = "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA"
COURSE = "MASTER IN MENTAL HEALTH COUNSELING"
TITLE = "FUNDAMENTALS OF MENTAL HEALTH COUNSELING"

_REG = {}


def F(size: int, weight: str = "regular") -> ImageFont.FreeTypeFont:
    """Font loader. weight: regular|medium|semibold|bold|black|serif|serifit"""
    key = (size, weight)
    if key in _REG:
        return _REG[key]
    files = {
        "regular":  "Inter-Regular.ttf",
        "medium":   "Inter-Medium.ttf",
        "semibold": "Inter-SemiBold.ttf",
        "bold":     "Inter-Bold.ttf",
        "italic":   "Inter-Italic.ttf",
        "display":  "Montserrat-SemiBold.ttf",
        "display2": "Montserrat-Bold.ttf",
        "black":    "Montserrat-ExtraBold.ttf",
        "serif":    "PlayfairDisplay-Bold.ttf",
        "serifit":  "PlayfairDisplay-BoldItalic.ttf",
    }
    f = ImageFont.truetype(os.path.join(FONTS, files[weight]), size)
    _REG[key] = f
    return f


# ---------------------------------------------------------------- text metrics
def text_width(draw: ImageDraw.ImageDraw, txt: str, font, tracking: float = 0.0) -> float:
    if not tracking:
        return draw.textlength(txt, font=font)
    return sum(draw.textlength(c, font=font) + tracking for c in txt) - tracking


def draw_text(draw: ImageDraw.ImageDraw, xy, txt, font, fill, tracking: float = 0.0,
              anchor_y: str = "top") -> float:
    """Draw text with optional letter tracking. Returns advance width."""
    x, y = xy
    if anchor_y == "middle":
        y -= font.size * 0.72
    elif anchor_y == "bottom":
        y -= font.size * 1.22
    if not tracking:
        draw.text((x, y), txt, font=font, fill=fill)
        return draw.textlength(txt, font=font)
    for c in txt:
        draw.text((x, y), c, font=font, fill=fill)
        x += draw.textlength(c, font=font) + tracking
    return x - xy[0]


def wrap(draw, txt, font, max_w, tracking=0.0):
    words, lines, cur = txt.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_width(draw, trial, font, tracking) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def paragraph(img, xy, txt, font, fill, max_w, tracking=0.0, leading=1.42,
              align="left", spacing=0.0):
    """Multi-paragraph, wrapped text. Returns (total_height, lines_drawn)."""
    d = ImageDraw.Draw(img)
    x, y = xy
    lh = int(font.size * leading)
    blocks = txt.split("\n")
    rows = []
    for b in blocks:
        rows.extend(wrap(d, b, font, max_w, tracking) if b.strip() else [""])
    for line in rows:
        lw = text_width(d, line, font, tracking)
        lx = x if align == "left" else (x + (max_w - lw) / 2 if align == "center" else x + max_w - lw)
        draw_text(d, (lx, y), line, font, fill, tracking)
        y += lh + spacing
    return y - xy[1], len(rows)


# ---------------------------------------------------------------- shapes
def vgrad(size, top, bottom):
    """Vertical gradient RGBA image."""
    w, h = size
    base = Image.new("RGB", (1, h))
    px = base.load()
    for y in range(h):
        t = y / max(1, h - 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return base.resize((w, h)).convert("RGBA")


def hgrad(size, left, right, alpha_left=255, alpha_right=255):
    w, h = size
    base = Image.new("RGBA", (w, 1))
    px = base.load()
    for x in range(w):
        t = x / max(1, w - 1)
        px[x, 0] = (int(left[0] + (right[0] - left[0]) * t),
                    int(left[1] + (right[1] - left[1]) * t),
                    int(left[2] + (right[2] - left[2]) * t),
                    int(alpha_left + (alpha_right - alpha_left) * t))
    return base.resize((w, h))


def diag_scrim(size, colour=(11, 20, 48), a0=235, a1=0, angle=0.45):
    """Diagonal corner scrim used behind cover/title typography."""
    w, h = size
    img = Image.new("RGBA", (w, h), colour + (0,))
    px = img.load()
    for y in range(h):
        for x in range(w):
            t = (x / w) * (1 - angle) + (y / h) * angle
            px[x, y] = colour + (int(a0 + (a1 - a0) * min(1.0, t * 1.9)),)
    return img


def panel(img, box, fill, radius=26, shadow=True, shadow_alpha=90, blur=26, offset=16,
          outline=None, outline_w=2):
    """Rounded translucent panel with a soft cast shadow."""
    x0, y0, x1, y1 = box
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + offset, x1, y1 + offset),
                                             radius, fill=(3, 6, 18, shadow_alpha))
        sh = sh.filter(ImageFilter.GaussianBlur(blur))
        img.alpha_composite(sh)
    d.rounded_rectangle(box, radius, fill=fill,
                        outline=outline, width=outline_w if outline else 0)
    img.alpha_composite(layer)


def rule(img, xy, w, h=3, colour=TEAL, radius=2, alpha=255):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((xy[0], xy[1], xy[0] + w, xy[1] + h), radius,
                        fill=colour + (alpha,) if len(colour) == 3 else colour)


def dot_grid(img, spacing=48, colour=(255, 255, 255), alpha=16, offset=(0, 0)):
    d = ImageDraw.Draw(img)
    for y in range(offset[1] % spacing, H, spacing):
        for x in range(offset[0] % spacing, W, spacing):
            d.ellipse((x, y, x + 2, y + 2), fill=colour + (alpha,))


# ---------------------------------------------------------------- frame furniture
def footer(img, scene_no: str, chapter: str = ""):
    """The locked footer band. Author credit is mandatory on every frame."""
    band_h = 78
    band = Image.new("RGBA", (W, band_h), (8, 14, 34, 210))
    img.alpha_composite(band, (0, H - band_h))
    d = ImageDraw.Draw(img)
    d.line((0, H - band_h, W, H - band_h), fill=NAVY_LINE + (170,), width=2)
    f = F(19, "medium")
    draw_text(d, (124, H - band_h + 29), TITLE, f, MUTED, tracking=1.5)
    # locked author credit — right aligned, teal divider, scene number last
    fx = F(19, "semibold")
    cw = text_width(d, CREDIT, fx, 1.5)
    nw = text_width(d, scene_no, f, 1.5)
    cx = W - 124 - nw - 34 - cw
    draw_text(d, (cx, H - band_h + 29), CREDIT, fx, IVORY, tracking=1.5)
    d.rectangle((cx + cw + 15, H - band_h + 26, cx + cw + 17, H - band_h + 50),
                fill=TEAL + (200,))
    draw_text(d, (W - 124 - nw, H - band_h + 29), scene_no, f, TEAL, tracking=1.5)


def chapter_tag(img, label: str, x=96, y=86, colour=TEAL):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x, y, x + 6, y + 26), 3, fill=colour + (255,))
    draw_text(d, (x + 20, y - 1), label.upper(), F(21, "semibold"), colour, tracking=2.6)


def progress_rail(img, pct, colour=TEAL):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 4), fill=(255, 255, 255, 26))
    d.rectangle((0, 0, int(W * pct), 4), fill=colour + (255,))


def vignette(img, strength=70):
    v = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(v)
    d.ellipse((-W * 0.35, -H * 0.55, W * 1.35, H * 1.55), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new("RGBA", (W, H), (4, 8, 22, strength))
    inv = v.point(lambda p: 255 - p)
    dark.putalpha(inv)
    img.alpha_composite(dark)


def backdrop(path=None, tint=None, tint_alpha=150, blur=0):
    """Base 1080p canvas, optionally from photographic art with a colour wash."""
    if path and os.path.exists(path):
        src = Image.open(path).convert("RGB")
        # cover-fit
        s = max(W / src.width, H / src.height)
        src = src.resize((int(src.width * s) + 1, int(src.height * s) + 1), Image.LANCZOS)
        left = (src.width - W) // 2
        top = (src.height - H) // 2
        img = src.crop((left, top, left + W, top + H)).convert("RGBA")
        if blur:
            img = img.filter(ImageFilter.GaussianBlur(blur))
        if tint:
            img.alpha_composite(Image.new("RGBA", (W, H), tint + (tint_alpha,)))
        return img
    return vgrad((W, H), INDIGO_SOFT, INDIGO)
