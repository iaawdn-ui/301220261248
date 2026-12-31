"""
SCENE 01 — Welcome and institutional dedication.

Three-minute prestige scene in four beats:
  A  0.6s ->   plaque + name letterpress           (holds all scene)
  B  40s  ->   three marks of leadership (cards)   (exit at 96s)
  C 100s  ->   the university plate (stat tiles)   (exit at 152s)
  D 156s  ->   "Thank you, Professor."             (to end)

All motion is translation / mask / opacity. No scaling.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

import engine as E
import theme as T

AMBER = T.AMBER
GOLD = (232, 189, 110)


# ------------------------------------------------------------------ furniture
def _background(duration):
    base = T.vgrad((T.W, T.H), (16, 30, 66), (7, 12, 30))
    # radial key light, pre-rendered once
    glow = Image.new("L", (T.W, T.H), 0)
    ImageDraw.Draw(glow).ellipse((T.W * 0.42, -T.H * 0.5, T.W * 1.28, T.H * 0.85), fill=120)
    glow = glow.filter(ImageFilter.GaussianBlur(190))
    warm = Image.new("RGBA", (T.W, T.H), (255, 176, 59, 0))
    warm.putalpha(glow.point(lambda v: int(v * 0.42)))
    base.alpha_composite(warm)
    cool = Image.new("L", (T.W, T.H), 0)
    ImageDraw.Draw(cool).ellipse((-T.W * 0.3, T.H * 0.35, T.W * 0.55, T.H * 1.4), fill=120)
    cool = cool.filter(ImageFilter.GaussianBlur(200))
    c2 = Image.new("RGBA", (T.W, T.H), (0, 194, 178, 0))
    c2.putalpha(cool.point(lambda v: int(v * 0.20)))
    base.alpha_composite(c2)
    T.dot_grid(base, spacing=64, colour=(255, 255, 255), alpha=10)
    T.vignette(base, 80)

    def fn(t):
        return base.copy()

    return fn


def _crest(w=232, h=292):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((1, 1, w - 2, h - 2), 22, fill=(12, 21, 48, 186),
                        outline=GOLD + (150,), width=2)
    d.rounded_rectangle((11, 11, w - 12, h - 12), 16, outline=(GOLD[0], GOLD[1], GOLD[2], 70),
                        width=1)
    # monogram
    mono = E.text_layer(["ADD"], T.F(86, "black"), T.IVORY, tracking=4)
    img.alpha_composite(mono, ((w - mono.width) // 2, 58))
    d = ImageDraw.Draw(img)
    d.rectangle((58, 186, w - 58, 188), fill=GOLD + (150,))
    phd = E.text_layer(["PhD"], T.F(30, "serif"), GOLD, tracking=3)
    img.alpha_composite(phd, ((w - phd.width) // 2, 200))
    return img


def _card(w, h, accent):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((0, 14, w - 1, h - 1), 20, fill=(2, 5, 14, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 2), 20, fill=(14, 25, 55, 200),
                        outline=(90, 130, 190, 60), width=1)
    d.rounded_rectangle((0, 0, 5, h - 2), 3, fill=accent + (255,))
    return img


def _tile(w, h, accent):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=(18, 32, 66, 210),
                        outline=(100, 140, 200, 60), width=1)
    d.rounded_rectangle((0, 0, w - 1, 4), 2, fill=accent + (230,))
    return img


# ------------------------------------------------------------------ scene
def build(duration):
    tracks = []
    base = _background(duration)

    # ---------- beat A : identity --------------------------------------
    crest = _crest()
    tracks.append(E.Track(crest, 124, 232, t0=0.70, dur=0.85, dy=42, ease="outquart"))

    T.chapter_tag  # (documented in theme)
    tag = E.text_layer(["IN HONOUR OF"], T.F(22, "display2"), GOLD, tracking=6.5)
    tracks.append(E.Track(tag, 400, 250, t0=1.05, dur=0.60, dy=24))

    f_name = T.F(64, "black")
    rows = E.word_layers(["PROFESSOR"], T.F(40, "display"), (198, 212, 236), (400, 300),
                         tracking=9.0)
    for i, (img, x, y, ink) in enumerate(rows):
        tracks.append(E.Track(img, x, y, t0=1.30, dur=0.70, dy=44, ease="outquart",
                              clip=(x - 6, 286, x + img.width + 6, y + ink + 2)))

    name2 = E.word_layers(["ADELEKE", "DANIEL"], f_name, T.IVORY, (396, 356), tracking=1.0)
    for i, (img, x, y, ink) in enumerate(name2):
        tracks.append(E.Track(img, x, y, t0=1.48 + i * 0.07, dur=0.76, dy=f_name.size * 0.95,
                              ease="outquart",
                              clip=(x - 8, 340, x + img.width + 8, y + ink + 3)))

    name3 = E.word_layers(["DUROJAIYE,", "PhD"], f_name, (72, 214, 200), (396, 442),
                          tracking=1.0)
    for i, (img, x, y, ink) in enumerate(name3):
        tracks.append(E.Track(img, x, y, t0=1.68 + i * 0.07, dur=0.80, dy=f_name.size * 0.95,
                              ease="outquart",
                              clip=(x - 8, 426, x + img.width + 8, y + ink + 3)))

    role = E.text_layer(["PRESIDENT & CHANCELLOR"],
                        T.F(27, "display2"), GOLD, tracking=4.2)
    tracks.append(E.Track(role, 400, 556, t0=2.30, dur=0.60, dy=22))
    uni = E.text_layer(["TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA"],
                       T.F(25, "semibold"), (214, 226, 245), tracking=2.4)
    tracks.append(E.Track(uni, 400, 600, t0=2.50, dur=0.60, dy=22))
    city = E.text_layer(["SHIRLEY, NEW YORK  ·  WORLD-CLASS ONLINE UNIVERSITY"],
                        T.F(21, "medium"), (150, 168, 200), tracking=2.0)
    tracks.append(E.Track(city, 400, 642, t0=2.66, dur=0.60, dy=22))

    # rule under the identity block (draws)
    rw = 1296
    bar = Image.new("RGBA", (rw, 2), GOLD + (140,))
    tracks.append(E.Track(bar, 124, 716, t0=2.95, dur=0.55, ease="outcubic", fade="none",
                          clip=lambda t: (124, 710, 124 + rw * E.ease_out_cubic(
                              E.clamp((t - 2.95) / 0.55)), 722)))

    # ---------- beat B : three marks -----------------------------------
    marks = [
        ("01", "A RELENTLESS COMMITMENT", "TO EXCELLENCE",
         "The follow-up question. The extra document.\nA curriculum earned, not assembled.", T.AMBER),
        ("02", "AN EXTRAORDINARY", "ACCESSIBILITY",
         "He makes time. The new student is heard as\ncarefully as the established professor.", T.TEAL),
        ("03", "A PROFOUND SENSE OF", "HUMAN DIGNITY",
         "Never a case. Never a number.\nAlways a life of infinite worth.", T.LAVENDER),
    ]
    cw, ch = 528, 214
    for i, (num, l1, l2, desc, accent) in enumerate(marks):
        x = 124 + i * (cw + 22)
        y = 748
        t0 = 40.0 + i * 0.45
        card = _card(cw, ch, accent)
        d = ImageDraw.Draw(card)
        T.draw_text(d, (26, 20), num, T.F(30, "black"), accent + (255,), tracking=2)
        T.draw_text(d, (26, 66), l1, T.F(21, "semibold"), (206, 219, 240), tracking=2.2)
        T.draw_text(d, (26, 94), l2, T.F(26, "black"), T.IVORY, tracking=1.6)
        T.paragraph(card, (26, 136), desc, T.F(19, "regular"), (176, 192, 220), cw - 52,
                    leading=1.35)
        tracks.append(E.Track(card, x, y, t0=t0, dur=0.70, dy=54, ease="outquart",
                              t_out=96.0 + i * 0.10, out_dy=-26, out_dur=0.55))

    # ---------- beat C : the university --------------------------------
    pw, ph = 1400, 232
    plate = _card(pw, ph, T.AMBER)
    d = ImageDraw.Draw(plate)
    T.draw_text(d, (34, 24), "THE INSTITUTION HE LEADS", T.F(20, "display2"),
                T.AMBER, tracking=4.5)
    tracks.append(E.Track(plate, 260, 744, t0=100.0, dur=0.75, dy=56, ease="outquart",
                          t_out=152.0, out_dy=-26, out_dur=0.55))

    stats = [("WORLD-CLASS", "Online university\nbased in Shirley, New York", T.AMBER),
             ("FLEXIBLE", "Study adapts to the\nstudent's life", T.TEAL),
             ("UNCOMPROMISED", "The standard never\nmoves for convenience", T.LAVENDER)]
    tw, th = 420, 126
    for i, (head, body, accent) in enumerate(stats):
        tile = _tile(tw, th, accent)
        d = ImageDraw.Draw(tile)
        T.draw_text(d, (22, 22), head, T.F(24, "black"), T.IVORY, tracking=1.6)
        T.paragraph(tile, (22, 62), body, T.F(18, "regular"), (176, 192, 220), tw - 44,
                    leading=1.32)
        tracks.append(E.Track(tile, 292 + i * (tw + 22), 802, t0=102.0 + i * 0.35, dur=0.65,
                              dy=40, ease="outquart", t_out=152.0 + i * 0.08,
                              out_dy=-24, out_dur=0.5))

    # ---------- beat D : gratitude -------------------------------------
    thanks = E.text_layer(["Thank you, Professor."], T.F(78, "serifit"), T.IVORY, tracking=0.5)
    tracks.append(E.Track(thanks, (T.W - thanks.width) // 2, 800, t0=156.0, dur=0.85,
                          dy=46, ease="outquart"))
    line = Image.new("RGBA", (560, 2), GOLD + (170,))
    tracks.append(E.Track(line, (T.W - 560) // 2, 918, t0=157.1, dur=0.55, ease="outcubic",
                          fade="none",
                          clip=lambda t: (int((T.W - 560) / 2), 914,
                                          int((T.W - 560) / 2) + 560 * E.ease_out_cubic(
                                              E.clamp((t - 157.1) / 0.55)), 922)))
    sub = E.text_layer(["Your leadership is the foundation this programme stands on."],
                       T.F(26, "medium"), (188, 202, 228), tracking=1.2)
    tracks.append(E.Track(sub, (T.W - sub.width) // 2, 940, t0=157.6, dur=0.70, dy=24))

    # ---------- persistent furniture -----------------------------------
    fb = Image.new("RGBA", (T.W, 78), (8, 14, 34, 216))
    d = ImageDraw.Draw(fb)
    d.line((0, 0, T.W, 0), fill=T.NAVY_LINE + (170,), width=2)
    T.draw_text(d, (124, 29), T.TITLE, T.F(19, "medium"), T.MUTED, tracking=1.5)
    cf = T.F(19, "semibold")
    cw2 = T.text_width(d, T.CREDIT, cf, 1.5)
    T.draw_text(d, (T.W - 124 - cw2 - 52, 29), T.CREDIT, cf, T.IVORY, tracking=1.5)
    d.rectangle((T.W - 124 - 40, 26, T.W - 124 - 38, 50), fill=T.TEAL + (200,))
    T.draw_text(d, (T.W - 124 - 30, 29), "01", T.F(19, "medium"), T.TEAL, tracking=1.5)
    tracks.append(E.Track(fb, 0, T.H - 78, t0=1.4, dur=0.65, dy=78, ease="outcubic"))

    ch_tag = E.text_layer(["MODULE 01  ·  INSTITUTIONAL DEDICATION"],
                          T.F(20, "semibold"), T.TEAL, tracking=3.0)
    tracks.append(E.Track(ch_tag, 124, 92, t0=1.0, dur=0.6, dy=18))

    rail = Image.new("RGBA", (T.W, 4), T.TEAL + (255,))
    tracks.append(E.Track(rail, 0, 0, t0=2.0, dur=0.3, ease="linear", fade="none",
                          clip=lambda t: (0, 0, T.W * E.clamp((t - 1.2) / max(duration - 1.2, 1)),
                                          4)))

    return base, tracks
