"""
SCENE 04 — Theoretical orientations.  (~6:36)

A persistent 2x2 orientation matrix on the left; each quadrant is spotlit as the
narration reaches it, while a right-hand panel carries the worked example. The CBT
loop animates with a marker travelling the cycle — translation only, no scaling.
"""
import math

from PIL import Image, ImageDraw, ImageFilter

import common as C
import engine as E
import theme as T

MODULE = "Module 04  ·  Theoretical orientations"

MX, MY = 124, 300
CW, CH, GAP = 520, 280, 20
PX, PY, PW, PH = 1240, 300, 556, 600

QUADS = [
    ("PSYCHODYNAMIC", "Much of mental life sits outside awareness. Early relationships form templates that replay.", T.AMBER),
    ("PERSON-CENTRED", "Growth is already inside the person. It is unlocked by congruence, acceptance and empathy.", T.TEAL),
    ("COGNITIVE-BEHAVIOURAL", "Distress is maintained by patterns of thought and patterns of action. Both can be examined.", T.LAVENDER),
    ("SYSTEMIC", "The person is always a node in a system. The symptom may rest in one while the stress lives in all.", (255, 140, 120)),
]

# beat windows (seconds) — where the narration is
W = {
    "psycho": (6.0, 80.0),
    "pc": (80.0, 172.0),
    "cbt": (172.0, 262.0),
    "sys": (262.0, 322.0),
    "common": (322.0, 396.0),
}


def glow_ring(w, h, colour, radius=20):
    img = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), radius, outline=colour + (255,), width=3)
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).rounded_rectangle((20, 20, 20 + w, 20 + h), radius,
                                         fill=colour + (60,))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), radius, outline=colour + (235,), width=3)
    return img


def dashed_circle(r, colour, dash=16, gap=12, width=2):
    size = r * 2 + 20
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    circ = 2 * math.pi * r
    step = dash + gap
    n = int(circ / step)
    for i in range(n):
        a0 = (i * 360 / n) - 90
        a1 = a0 + (dash / step) * (360 / n)
        d.arc((10, 10, size - 10, size - 10), a0, a1, fill=colour + (200,), width=width)
    return img


def build(duration):
    tracks = []

    tracks.append(E.Track(C.kicker("THEORY IS A MAP, NOT A BADGE", T.AMBER), 124, 158,
                          t0=0.6, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("FOUR MAPS  ·  ONE CLIENT", 50), 124, 194,
                          t0=0.75, dur=0.7, dy=26, clip=(110, 176, 1500, 258)))

    # ---------------- the 2x2 matrix ----------------------------------
    for i, (name, body, colour) in enumerate(QUADS):
        x = MX + (i % 2) * (CW + GAP)
        y = MY + (i // 2) * (CH + GAP)
        box = C.card(CW, CH, colour, fill=(13, 24, 52, 214))
        d = ImageDraw.Draw(box)
        T.draw_text(d, (28, 26), name, T.F(26, "black"), colour, tracking=2.4)
        d.rectangle((28, 76, CW - 28, 78), fill=colour + (110,))
        T.paragraph(box, (28, 106), body, T.F(22, "regular"), (206, 219, 240), CW - 56,
                    leading=1.4)
        tracks.append(E.Track(box, x, y, t0=4.0 + i * 0.35, dur=0.72, dy=44, ease="outquart"))

    # spotlights on the active quadrant
    for key, idx, t0 in [("psycho", 0, 8.0), ("pc", 1, 82.0), ("cbt", 2, 174.0),
                         ("sys", 3, 264.0)]:
        colour = QUADS[idx][2]
        x = MX + (idx % 2) * (CW + GAP)
        y = MY + (idx // 2) * (CH + GAP)
        tracks.append(E.Track(glow_ring(CW, CH, colour), x - 20, y - 20, t0=t0, dur=0.6,
                              fade="in", t_out=W[key][1] - 2, out_dur=0.5, out_dy=0))

    # ---------------- right panel: the worked examples -----------------
    # 1. psychodynamic — Ada
    ada = C.card(PW, PH, T.AMBER, fill=(12, 22, 48, 224))
    d = ImageDraw.Draw(ada)
    T.draw_text(d, (30, 26), "IN THE ROOM  ·  ADA", T.F(20, "display2"), T.AMBER, tracking=3.0)
    T.paragraph(ada, (30, 74),
                "She arrives twelve minutes early, apologises for taking up time, "
                "and asks whether you are disappointed in her.",
                T.F(23, "regular"), (214, 226, 245), PW - 60, leading=1.42)
    d = ImageDraw.Draw(ada)
    d.rectangle((30, 300, PW - 30, 302), fill=(120, 150, 210, 90))
    T.draw_text(d, (30, 322), "THE HYPOTHESIS", T.F(19, "semibold"), T.MUTED, tracking=2.6)
    T.paragraph(ada, (30, 358),
                "Not that she is too polite.\nThat she has learned: existing requires apology.",
                T.F(26, "semibold"), T.IVORY, PW - 60, leading=1.36)
    tracks.append(E.Track(ada, PX, PY, t0=W["psycho"][0] + 2, dur=0.7, dy=30,
                          t_out=W["psycho"][1] - 2, out_dy=-24, out_dur=0.5))

    # 2. person-centred — the reflection
    pc = C.card(PW, PH, T.TEAL, fill=(12, 22, 48, 224))
    d = ImageDraw.Draw(pc)
    T.draw_text(d, (30, 26), "IN THE ROOM  ·  THE REFLECTION", T.F(20, "display2"),
                T.TEAL, tracking=3.0)
    T.draw_text(d, (30, 78), "CLIENT", T.F(18, "semibold"), T.MUTED, tracking=2.6)
    T.paragraph(pc, (30, 108), "\"I'm fine. I'm just tired.\"", T.F(27, "regular"),
                (214, 226, 245), PW - 60, leading=1.35)
    d = ImageDraw.Draw(pc)
    d.rectangle((30, 190, PW - 30, 192), fill=(120, 150, 210, 90))
    T.draw_text(d, (30, 214), "COUNSELLOR", T.F(18, "semibold"), T.TEAL, tracking=2.6)
    T.paragraph(pc, (30, 248),
                "\"You're telling me you're fine —\nand you also sound like someone\nwho is very tired of being fine.\"",
                T.F(25, "regular"), T.IVORY, PW - 60, leading=1.42)
    tracks.append(E.Track(pc, PX, PY, t0=W["pc"][0] + 6, dur=0.7, dy=30,
                          t_out=W["pc"][1] - 2, out_dy=-24, out_dur=0.5))

    # 3. CBT loop
    cx, cy, r = PX + PW // 2, PY + 268, 150
    ring = dashed_circle(r, T.LAVENDER)
    tracks.append(E.Track(ring, cx - r - 10, cy - r - 10, t0=W["cbt"][0] + 8, dur=0.7,
                          t_out=W["cbt"][1] - 2, out_dy=-20, out_dur=0.5))
    nodes = [("THOUGHT", -90), ("EMOTION", 0), ("BEHAVIOUR", 90), ("SITUATION", 180)]
    for i, (label, ang) in enumerate(nodes):
        rad = math.radians(ang)
        nx = cx + math.cos(rad) * r
        ny = cy + math.sin(rad) * r
        chip = C.chip(label, T.F(18, "semibold"), T.LAVENDER, pad=(18, 10))
        tracks.append(E.Track(chip, nx - chip.width / 2, ny - chip.height / 2,
                              t0=W["cbt"][0] + 10 + i * 0.3, dur=0.5, dy=14,
                              t_out=W["cbt"][1] - 2, out_dy=-18, out_dur=0.45))
    dot = Image.new("RGBA", (18, 18), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dot)
    dd.ellipse((0, 0, 17, 17), fill=T.TEAL + (255,))
    dd.ellipse((3, 3, 14, 14), fill=T.IVORY + (255,))

    def orbit(t):
        a = math.radians(-90 + ((t - W["cbt"][0] - 11) * 42.0))
        return cx + math.cos(a) * r - 9, cy + math.sin(a) * r - 9

    tracks.append(E.Track(dot, 0, 0, t0=W["cbt"][0] + 11, dur=0.5, pos=orbit,
                          t_out=W["cbt"][1] - 2, out_dy=-18, out_dur=0.4))
    loop_cap = E.text_layer(["A loop has no beginning and no end —", "so you can enter anywhere."],
                            T.F(23, "medium"), (206, 219, 240), tracking=0.2, leading=1.4)
    tracks.append(E.Track(loop_cap, PX + 20, PY + PH - 66, t0=W["cbt"][0] + 40, dur=0.6,
                          dy=18, t_out=W["cbt"][1] - 2, out_dy=-18, out_dur=0.45))

    # 4. systemic — Mr. Bello
    sys_p = C.card(PW, PH, (255, 140, 120), fill=(12, 22, 48, 224))
    d = ImageDraw.Draw(sys_p)
    T.draw_text(d, (30, 26), "IN THE ROOM  ·  MR. BELLO", T.F(20, "display2"),
                (255, 140, 120), tracking=3.0)
    T.paragraph(sys_p, (30, 74),
                "Fifty-eight. Widowed a year ago. Low mood, no appetite. "
                "His son lives abroad and calls on Sundays.",
                T.F(23, "regular"), (214, 226, 245), PW - 60, leading=1.42)
    d = ImageDraw.Draw(sys_p)
    d.rectangle((30, 250, PW - 30, 252), fill=(120, 150, 210, 90))
    T.draw_text(d, (30, 272), "THE QUESTION NOBODY ASKED", T.F(19, "semibold"),
                T.MUTED, tracking=2.6)
    T.paragraph(sys_p, (30, 308),
                "What changed in the family when she died?\nWhat role did she hold that has not\nbeen reassigned?",
                T.F(24, "semibold"), T.IVORY, PW - 60, leading=1.4)
    tracks.append(E.Track(sys_p, PX, PY, t0=W["sys"][0] + 6, dur=0.7, dy=30,
                          t_out=W["sys"][1] - 2, out_dy=-24, out_dur=0.5))

    # 5. common factors
    cf = C.card(PW, PH, T.AMBER, fill=(12, 22, 48, 224))
    d = ImageDraw.Draw(cf)
    T.draw_text(d, (30, 26), "THE COMMON FACTORS", T.F(20, "display2"), T.AMBER, tracking=3.0)
    T.paragraph(cf, (30, 74),
                "A substantial part of the benefit comes from what every competent model shares.",
                T.F(22, "regular"), (206, 219, 240), PW - 60, leading=1.4)
    tracks.append(E.Track(cf, PX, PY, t0=W["common"][0] + 4, dur=0.7, dy=30))
    factors = ["The alliance", "The client's own resources", "The counsellor's credibility",
               "The structure of the work"]
    for i, f in enumerate(factors):
        row = E.text_layer(["•  " + f], T.F(25, "semibold"), T.IVORY, tracking=0.2)
        tracks.append(E.Track(row, PX + 30, PY + 216 + i * 68, t0=W["common"][0] + 14 + i * 4.5,
                              dur=0.55, dy=18))

    verdict = E.text_layer(["A model is a delivery system", "for relationship, structure and skill."],
                           T.F(23, "medium"), (206, 219, 240), tracking=0.2, leading=1.4)
    tracks.append(E.Track(verdict, PX + 30, PY + 500, t0=W["common"][0] + 34, dur=0.6, dy=18))

    # closing statement under the matrix
    C.draw_rule(tracks, MX, 924, 380, T.TEAL, t0=W["common"][0] + 40, dur=0.6)
    close = E.text_layer(["Not which theory is right — but which map helps this person."],
                         T.F(25, "medium"), (200, 214, 238), tracking=0.2)
    tracks.append(E.Track(close, MX, 944, t0=W["common"][0] + 41.5, dur=0.7, dy=18))

    C.furniture(tracks, "04", MODULE, duration)
    return C.plate_bg(duration), tracks
