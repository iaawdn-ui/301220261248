"""
SCENE 03 — Historical roots and professional identity.  (~5:30)

A scrubbing timeline: the rail draws itself left to right, a playhead travels it,
and nine milestone nodes pop in as the narration reaches them. Four era bands
underneath name the currents that shaped the profession.
"""
from PIL import Image, ImageDraw, ImageFilter

import common as C
import engine as E
import theme as T

MODULE = "Module 03  ·  History and identity"

RAIL_Y = 596
X0, X1 = 168, 1756

NODES = [
    ("1790s", "Moral treatment\ndignity over chains", T.AMBER, 8.0),
    ("1908", "Vocational guidance\nFrank Parsons", T.TEAL, 40.0),
    ("1942", "Rogers\nCounseling and\nPsychotherapy", T.AMBER, 66.0),
    ("1946", "APA Division 17\ncounseling psychology", T.LAVENDER, 92.0),
    ("1960s", "Behaviour therapy\nspecific problems", T.TEAL, 122.0),
    ("1970s–80s", "Licensure and\naccredited training", T.AMBER, 178.0),
    ("1980s", "The multicultural\nturn", (255, 140, 120), 208.0),
    ("1990s–2000s", "Evidence-based\npractice", T.LAVENDER, 258.0),
    ("2020", "Telehealth\ngoes mainstream", T.TEAL, 288.0),
]

ERAS = [("MORAL TREATMENT", 0, 2, T.AMBER),
        ("THE GUIDANCE MOVEMENT", 2, 4, T.TEAL),
        ("PROFESSIONALISATION", 4, 7, T.LAVENDER),
        ("THE EVIDENCE ERA", 7, 9, (255, 140, 120))]


def node_x(i, n=len(NODES)):
    return X0 + (X1 - X0) * i / (n - 1)


def build(duration):
    tracks = []

    tracks.append(E.Track(C.kicker("A DISCIPLINE WITH A CONSCIENCE", T.AMBER), 124, 158,
                          t0=0.6, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("TWO HUNDRED YEARS OF ASKING", 50), 124, 194,
                          t0=0.75, dur=0.7, dy=26, clip=(110, 176, 1500, 258)))
    tracks.append(E.Track(C.heading("BETTER QUESTIONS", 50, T.TEAL), 124, 258,
                          t0=0.9, dur=0.7, dy=26, clip=(110, 240, 1500, 322)))

    # ---------------- the rail ----------------------------------------
    rail = Image.new("RGBA", (X1 - X0, 4), (255, 255, 255, 46))
    tracks.append(E.Track(rail, X0, RAIL_Y - 2, t0=3.4, dur=0.3, ease="linear"))
    fill = Image.new("RGBA", (X1 - X0, 4), T.TEAL + (255,))
    tracks.append(E.Track(
        fill, X0, RAIL_Y - 2, t0=3.5, dur=0.4, ease="linear", fade="none",
        clip=lambda t: (X0, RAIL_Y - 8,
                        X0 + (X1 - X0) * E.ease_in_out_sine(
                            E.clamp((t - 3.5) / min(5.0, duration - 4))), RAIL_Y + 8)))

    # ---------------- travelling playhead -----------------------------
    head = Image.new("RGBA", (26, 26), (0, 0, 0, 0))
    d = ImageDraw.Draw(head)
    d.ellipse((5, 5, 21, 21), fill=T.TEAL + (255,))
    d.ellipse((0, 0, 25, 25), outline=T.TEAL + (110,), width=2)
    def head_x(t):
        return X0 + (X1 - X0) * E.ease_in_out_sine(
            E.clamp((t - 5.0) / max(duration - 9.0, 1.0)))

    tracks.append(E.Track(head, 0, 0, t0=5.0, dur=0.45, ease="linear",
                          pos=lambda t: (head_x(t) - 13, RAIL_Y - 13)))

    # ---------------- milestone nodes ---------------------------------
    for i, (year, name, colour, t0) in enumerate(NODES):
        x = node_x(i)
        dot = Image.new("RGBA", (22, 22), (0, 0, 0, 0))
        dd = ImageDraw.Draw(dot)
        dd.ellipse((0, 0, 21, 21), fill=(9, 16, 40, 255), outline=colour + (255,), width=3)
        dd.ellipse((7, 7, 14, 14), fill=colour + (255,))
        tracks.append(E.Track(dot, x - 11, RAIL_Y - 11, t0=t0, dur=0.5, dy=-16, ease="back"))

        yr = E.text_layer([year], T.F(30, "black"), colour, tracking=1.0)
        tracks.append(E.Track(yr, x - yr.width / 2, RAIL_Y - 74, t0=t0 + 0.12, dur=0.55,
                              dy=18, clip=(x - 120, RAIL_Y - 96, x + 120, RAIL_Y - 30)))

        lines = name.split("\n")
        lab = E.text_layer(lines, T.F(19, "semibold"), (206, 219, 240), tracking=0.3,
                           leading=1.25)
        ly = RAIL_Y + 26 + (56 if i % 2 else 0)   # stagger to avoid label collisions
        tracks.append(E.Track(lab, x - 84, ly, t0=t0 + 0.2, dur=0.55, dy=16))

    # ---------------- era bands ---------------------------------------
    bw, bh = 400, 66
    for (label, a, b, colour), t0 in zip(ERAS, [12.0, 52.0, 96.0, 196.0]):
        w = int(node_x(b - 1) - node_x(a) + 150)
        band = Image.new("RGBA", (w, bh), (0, 0, 0, 0))
        d = ImageDraw.Draw(band)
        d.rounded_rectangle((0, 0, w - 1, bh - 1), 12, fill=(12, 22, 48, 200),
                            outline=colour + (90,), width=1)
        d.rounded_rectangle((0, 0, w - 1, 4), 2, fill=colour + (240,))
        T.draw_text(d, (20, 22), label, T.F(19, "display2"), colour, tracking=2.6)
        tracks.append(E.Track(band, node_x(a) - 24, 760, t0=t0, dur=0.7, dy=34,
                              ease="outquart"))

    # ---------------- closing statement -------------------------------
    C.draw_rule(tracks, 124, 896, 420, T.TEAL, t0=300.0, dur=0.6)
    closing = E.text_layer(["Each current made the profession more honest about",
                            "what it actually knew."],
                           T.F(27, "medium"), (200, 214, 238), tracking=0.3, leading=1.35)
    tracks.append(E.Track(closing, 124, 916, t0=301.5, dur=0.7, dy=22))

    C.furniture(tracks, "03", MODULE, duration)
    return C.plate_bg(duration), tracks

