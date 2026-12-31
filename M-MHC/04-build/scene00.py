"""
SCENE 00 — Cold open / title.
Demonstrates THE TRIUNE REVEAL:
  beat 1  Light Panel wipe          0.55s -> 1.15s
  beat 2  Letterpress Rise          title words, 70 ms stagger
  beat 3  Supporting Cascade        rule draw, subtitle, footer band, rail
Motion is translation + mask + opacity only. No scaling anywhere.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

import engine as E
import theme as T

PLATE = os.path.join(T.IMAGES, "00-cover-raw.png")
PANEL_X0, PANEL_Y0, PANEL_X1, PANEL_Y1 = 78, 236, 1130, 862


def _plate():
    src = Image.open(PLATE).convert("RGB")
    # pre-scale to give 60 px of parallax room on every side (translation, not zoom)
    s = max((T.W + 160) / src.width, (T.H + 160) / src.height)
    src = src.resize((int(src.width * s) + 2, int(src.height * s) + 2), Image.LANCZOS)
    return src.convert("RGBA")


_PLATE = None


def _scrim():
    """Diagonal indigo scrim so type stays legible over the photograph."""
    sw, sh = 200, 120
    g = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    px = g.load()
    for y in range(sh):
        for x in range(sw):
            t = (x / sw) * 0.88 + (y / sh) * 0.30
            a = max(0.0, min(1.0, 1.18 - t * 1.40))
            px[x, y] = (8, 14, 38, int(250 * (a ** 1.3)))
    return g.resize((T.W, T.H), Image.LANCZOS)


_SCRIM = None


def base_fn_factory(duration):
    global _PLATE, _SCRIM
    if _PLATE is None:
        _PLATE = _plate()
    if _SCRIM is None:
        _SCRIM = _scrim()

    def base(t):
        # slow parallax drift: 34 px over the scene, right to left (translation only)
        p = t / max(duration, 0.001)
        ox = int(80 - 34 * p)
        oy = int(80 - 12 * p)
        canvas = _PLATE.crop((ox, oy, ox + T.W, oy + T.H)).copy()
        canvas.alpha_composite(_SCRIM)
        return canvas

    return base


def _round_panel(w, h, radius=30):
    """Soft translucent panel with gradient edge light."""
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=(9, 17, 44, 150),
                        outline=(120, 150, 210, 46), width=2)
    # subtle top-left light sweep
    gl = T.hgrad((w, h), (255, 255, 255), (255, 255, 255), 34, 0)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, int(h * 0.42)), radius,
                                           fill=255)
    gl.putalpha(mask.point(lambda v: int(v * 0.10)))
    img.alpha_composite(gl)
    return img


def _rule(w, h=4):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=T.TEAL)
    return img


def build(duration):
    tracks = []

    # ---------- beat 1: the light panel -------------------------------
    pw, ph = PANEL_X1 - PANEL_X0, PANEL_Y1 - PANEL_Y0
    panel = _round_panel(pw, ph)
    tracks.append(E.Track(
        panel, PANEL_X0, PANEL_Y0, t0=0.55, dur=0.62, dx=-90, ease="outcubic",
        fade="in",
        clip=lambda t: (PANEL_X0 - 40, PANEL_Y0 - 40,
                        PANEL_X0 + pw * E.ease_out_cubic(E.clamp((t - 0.55) / 0.62)) + 40,
                        PANEL_Y1 + 40)))

    # ---------- beat 2: letterpress rise ------------------------------
    ey = 300
    eyebrow = E.text_layer(["MASTER IN MENTAL HEALTH COUNSELING"],
                           T.F(23, "display2"), T.TEAL, tracking=5.4)
    tracks.append(E.Track(eyebrow, 124, ey, t0=0.95, dur=0.60, dy=26, ease="outquart"))

    # accent rule (beat 3, drawn left -> right)
    rw = 150
    tracks.append(E.Track(
        _rule(rw, 4), 124, 352, t0=2.30, dur=0.40, ease="linear", fade="none",
        clip=lambda t: (124, 344, 124 + rw * E.ease_out_cubic(
            E.clamp((t - 2.30) / 0.40)), 362)))

    # title words
    f_top = T.F(52, "display")
    tops = E.word_layers(["FUNDAMENTALS", "OF"], f_top, (214, 226, 245),
                         (124, 398), tracking=9.0)
    for i, (img, x, y, ink) in enumerate(tops):
        tracks.append(E.Track(img, x, y, t0=1.15 + i * 0.07, dur=0.70, dy=f_top.size * 0.95,
                              ease="outquart",
                              clip=(x - 6, 360, x + img.width + 6, y + ink + 2)))

    f_big = T.F(116, "black")
    line2 = E.word_layers(["MENTAL", "HEALTH"], f_big, T.IVORY, (120, 478), tracking=1.5)
    for i, (img, x, y, ink) in enumerate(line2):
        tracks.append(E.Track(img, x, y, t0=1.34 + i * 0.07, dur=0.74,
                              dy=f_big.size * 0.95, ease="outquart",
                              clip=(x - 8, 440, x + img.width + 8, y + ink + 3)))

    line3 = E.word_layers(["COUNSELING"], f_big, (72, 226, 214), (120, 606), tracking=1.5)
    for img, x, y, ink in line3:
        tracks.append(E.Track(img, x, y, t0=1.55, dur=0.78, dy=f_big.size * 0.95,
                              ease="outquart",
                              clip=(x - 8, 570, x + img.width + 8, y + ink + 3)))

    # ---------- beat 3: cascade ---------------------------------------
    sub = E.text_layer(["A FULL VIDEO LECTURE   ·   60+ MINUTES   ·   1080p"],
                       T.F(27, "medium"), (206, 219, 240), tracking=2.6)
    tracks.append(E.Track(sub, 124, 786, t0=2.62, dur=0.66, dy=30, ease="outquart"))

    # footer band + locked author credit
    fb = Image.new("RGBA", (T.W, 78), (8, 14, 34, 216))
    d = ImageDraw.Draw(fb)
    d.line((0, 0, T.W, 0), fill=T.NAVY_LINE + (170,), width=2)
    T.draw_text(d, (124, 29), T.TITLE, T.F(19, "medium"), T.MUTED, tracking=1.5)
    cf = T.F(19, "semibold")
    cw = T.text_width(d, T.CREDIT, cf, 1.5)
    T.draw_text(d, (T.W - 124 - cw, 29), T.CREDIT, cf, T.IVORY, tracking=1.5)
    tracks.append(E.Track(fb, 0, T.H - 78, t0=3.05, dur=0.62, dy=78, ease="outcubic"))

    # progress rail across the top (fills over the scene)
    rail_bg = Image.new("RGBA", (T.W, 4), (255, 255, 255, 26))
    tracks.append(E.Track(rail_bg, 0, 0, t0=3.30, dur=0.30, ease="linear"))
    rail = Image.new("RGBA", (T.W, 4), T.TEAL + (255,))
    tracks.append(E.Track(
        rail, 0, 0, t0=3.30, dur=0.30, ease="linear", fade="none",
        clip=lambda t: (0, 0, T.W * E.clamp((t - 3.4) / max(duration - 3.4, 1.0)), 4)))

    return base_fn_factory(duration), tracks
