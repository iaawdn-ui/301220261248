"""
Shared visual system for the content scenes (02-13).

Every content scene sits on the same photographic world as the cover: the counselling
room, washed in midnight indigo at low opacity, with a slow parallax drift. Motion is
translation / mask / opacity only.
"""
import os

from PIL import Image, ImageDraw, ImageFilter

import engine as E
import theme as T

PLATE = os.path.join(T.IMAGES, "00-cover-raw.png")

_PLATE = None
_WASH = None


def _load():
    global _PLATE, _WASH
    if _PLATE is not None:
        return
    src = Image.open(PLATE).convert("RGB")
    s = max((T.W + 200) / src.width, (T.H + 200) / src.height)
    src = src.resize((int(src.width * s) + 2, int(src.height * s) + 2), Image.LANCZOS)
    _PLATE = src.convert("RGBA")

    # indigo wash: keeps a hint of the photograph, strong enough for type
    wash = Image.new("RGBA", (T.W, T.H), (9, 16, 40, 0))
    px = wash.load()
    for y in range(T.H):
        for x in range(0, T.W, 4):
            base = 196 + int(26 * (x / T.W))
            a = min(252, base)
            for dx in range(4):
                if x + dx < T.W:
                    px[x + dx, y] = (9, 16, 40, a)
    _WASH = wash


_OVERLAY = {}


def _overlay(wash_alpha=None):
    """Wash + dot field + vignette baked into ONE static RGBA layer, computed once.

    Compositing this per frame is a single alpha_composite, which is what keeps the
    engine at ~1.2x realtime instead of 0.5x.
    """
    key = wash_alpha
    if key in _OVERLAY:
        return _OVERLAY[key]
    _load()
    ov = Image.new("RGBA", (T.W, T.H), (0, 0, 0, 0))
    ov.alpha_composite(_WASH)
    if wash_alpha:
        ov.alpha_composite(Image.new("RGBA", (T.W, T.H), (8, 14, 36, wash_alpha)))
    dots = Image.new("RGBA", (T.W, T.H), (0, 0, 0, 0))
    T.dot_grid(dots, spacing=72, colour=(255, 255, 255), alpha=9)
    ov.alpha_composite(dots)
    # vignette
    v = Image.new("L", (T.W, T.H), 0)
    ImageDraw.Draw(v).ellipse((-T.W * 0.35, -T.H * 0.55, T.W * 1.35, T.H * 1.55), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new("RGBA", (T.W, T.H), (4, 8, 22, 96))
    dark.putalpha(v.point(lambda p: 255 - p))
    ov.alpha_composite(dark)
    _OVERLAY[key] = ov
    return ov


def plate_bg(duration, wash_alpha=None, drift=(30, 10)):
    """Photographic backdrop with a slow translation-only drift."""
    ov = _overlay(wash_alpha)

    def fn(t):
        p = t / max(duration, 0.001)
        ox = int(100 - drift[0] * p)
        oy = int(100 - drift[1] * p)
        canvas = _PLATE.crop((ox, oy, ox + T.W, oy + T.H)).copy()
        canvas.alpha_composite(ov)
        return canvas

    return fn


def flat_bg(colour=(9, 16, 40), alpha=238, duration=1.0):
    _load()

    def fn(t):
        canvas = _PLATE.crop((100, 100, 100 + T.W, 100 + T.H)).copy()
        canvas.alpha_composite(Image.new("RGBA", (T.W, T.H), colour + (alpha,)))
        T.dot_grid(canvas, spacing=72, colour=(255, 255, 255), alpha=8)
        T.vignette(canvas, 90)
        return canvas

    return fn


# ------------------------------------------------------------------ parts
def card(w, h, accent, fill=(14, 25, 55, 200), radius=20, bar=True, outline=True):
    img = Image.new("RGBA", (w, h + 18), (0, 0, 0, 0))
    sh = Image.new("RGBA", (w, h + 18), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((0, 14, w - 1, h + 12), radius, fill=(2, 5, 14, 115))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h), radius, fill=fill,
                        outline=(90, 130, 190, 60) if outline else None,
                        width=1 if outline else 0)
    if bar:
        d.rounded_rectangle((0, 0, 5, h), 3, fill=accent + (255,))
    return img


def chip(label, font=None, accent=None, pad=(22, 12), fill=(20, 34, 68, 214)):
    accent = accent or T.TEAL
    font = font or T.F(24, "semibold")
    probe = ImageDraw.Draw(Image.new("L", (8, 8)))
    tw = T.text_width(probe, label, font, 1.4)
    w = int(tw) + pad[0] * 2 + 10
    h = font.size + pad[1] * 2
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=fill,
                        outline=accent + (110,), width=1)
    d.ellipse((pad[0] - 4, h // 2 - 3, pad[0] + 2, h // 2 + 3), fill=accent + (255,))
    T.draw_text(d, (pad[0] + 12, pad[1] - 1), label, font, T.IVORY, tracking=1.4)
    return img


def heading(text, size=62, colour=None, tracking=1.2):
    return E.text_layer([text], T.F(size, "black"), colour or T.IVORY, tracking=tracking)


def kicker(text, colour=None):
    return E.text_layer([text], T.F(21, "display2"), colour or T.TEAL, tracking=4.2)


def rule_bar(w, colour=None, h=3):
    colour = colour or T.TEAL
    img = Image.new("RGBA", (w, h), colour + (255,))
    return img


def draw_rule(tracks, x, y, w, colour=None, t0=0.0, dur=0.5, h=3):
    tracks.append(E.Track(
        rule_bar(w, colour, h), x, y, t0=t0, dur=dur, ease="outcubic", fade="none",
        clip=lambda t, x=x, y=y, w=w, h=h, t0=t0, dur=dur: (
            x, y - 6, x + w * E.ease_out_cubic(E.clamp((t - t0) / dur)), y + h + 6)))


def furniture(tracks, scene_no, module_label, duration, colour=None):
    """Footer band (locked author credit), chapter tag and the progress rail."""
    colour = colour or T.TEAL
    fb = Image.new("RGBA", (T.W, 78), (8, 14, 34, 218))
    d = ImageDraw.Draw(fb)
    d.line((0, 0, T.W, 0), fill=T.NAVY_LINE + (170,), width=2)
    T.draw_text(d, (124, 29), T.TITLE, T.F(19, "medium"), T.MUTED, tracking=1.5)
    cf = T.F(19, "semibold")
    cw = T.text_width(d, T.CREDIT, cf, 1.5)
    T.draw_text(d, (T.W - 124 - cw - 52, 29), T.CREDIT, cf, T.IVORY, tracking=1.5)
    d.rectangle((T.W - 124 - 40, 26, T.W - 124 - 38, 50), fill=colour + (200,))
    T.draw_text(d, (T.W - 124 - 30, 29), scene_no, T.F(19, "medium"), colour, tracking=1.5)
    tracks.append(E.Track(fb, 0, T.H - 78, t0=1.2, dur=0.65, dy=78, ease="outcubic"))

    tag = E.text_layer([module_label.upper()], T.F(20, "semibold"), colour, tracking=3.0)
    tracks.append(E.Track(tag, 124, 92, t0=0.9, dur=0.6, dy=18))

    rail = Image.new("RGBA", (T.W, 4), colour + (255,))
    tracks.append(E.Track(rail, 0, 0, t0=1.8, dur=0.3, ease="linear", fade="none",
                          clip=lambda t: (0, 0, T.W * E.clamp((t - 1.0) / max(duration - 1.0, 1)),
                                          4)))
