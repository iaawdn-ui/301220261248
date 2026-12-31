"""
SCENE 12 — Synthesis: ten takeaways.  (~2:22)

Ten tiles cascade 70 ms apart, then the scene re-frames the whole lecture as the
four-task shape of the work.
"""
from PIL import Image, ImageDraw

import common as C
import engine as E
import theme as T

MODULE = "Module 12  ·  Synthesis"

TAKEAWAYS = [
    ("01", "The relationship is the instrument,\nnot the courtesy.", T.TEAL),
    ("02", "Not an advice machine — a trained\ncompanion in another's thinking.", T.TEAL),
    ("03", "Know your scope. Refer without\nshame when it is not yours.", T.AMBER),
    ("04", "Theory is a map, not a badge.\nChoose it, explain it, hold it lightly.", T.AMBER),
    ("05", "The stages matter. The commonest\nerror is rushing stage one.", T.LAVENDER),
    ("06", "Goals, tasks and bond: the alliance\nis the engine of change.", T.LAVENDER),
    ("07", "Skill without warmth is a technique.\nWarmth without skill is a chat.", T.TEAL),
    ("08", "Assessment explains what is happening.\nFormulation says why.", T.AMBER),
    ("09", "Ethics is why the public trusts us.\nCulture is the ground, not a footnote.", (255, 140, 120)),
    ("10", "Ask directly. Plan together.\nDocument honestly. Care for yourself.", (255, 140, 120)),
]

STEPS = [("1", "Make the room safe\nenough to tell it accurately"),
         ("2", "See the shape of the story\nwithout shame"),
         ("3", "Find the one place\nthat can actually move"),
         ("4", "Make yourself\nprogressively unnecessary")]


def build(duration):
    tracks = []

    tracks.append(E.Track(C.kicker("TEN THINGS TO CARRY OUT OF THIS ROOM", T.AMBER),
                          124, 150, t0=0.5, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("THE LECTURE IN TEN SENTENCES", 46), 124, 184,
                          t0=0.65, dur=0.7, dy=26, clip=(110, 168, 1500, 244)))

    # ---------------- the ten tiles -----------------------------------
    tw, th = 316, 152
    for i, (num, text, colour) in enumerate(TAKEAWAYS):
        col, row = i % 5, i // 5
        x = 124 + col * (tw + 16)
        y = 268 + row * (th + 16)
        box = C.card(tw, th, colour, fill=(12, 22, 48, 212))
        d = ImageDraw.Draw(box)
        T.draw_text(d, (22, 16), num, T.F(24, "black"), colour, tracking=1.6)
        T.paragraph(box, (22, 52), text, T.F(19, "medium"), (214, 226, 245), tw - 44,
                    leading=1.32)
        tracks.append(E.Track(box, x, y, t0=6.0 + i * 4.2, dur=0.6, dy=30, ease="outquart",
                              t_out=98.0 + i * 0.03, out_dy=-18, out_dur=0.4))

    # ---------------- the shape of the work ---------------------------
    tracks.append(E.Track(C.kicker("THE SHAPE OF THE WORK", T.TEAL), 124, 300,
                          t0=100.0, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("FOUR TASKS, IN ORDER", 44), 124, 334,
                          t0=101.0, dur=0.7, dy=24, clip=(110, 318, 1200, 394)))
    for i, (num, text) in enumerate(STEPS):
        x = 124 + i * 410
        box = C.card(392, 236, T.TEAL if i < 3 else T.AMBER, fill=(12, 22, 48, 214))
        d = ImageDraw.Draw(box)
        d.ellipse((24, 22, 70, 68), fill=(T.TEAL if i < 3 else T.AMBER) + (46,),
                  outline=(T.TEAL if i < 3 else T.AMBER) + (210,), width=2)
        T.draw_text(d, (40, 30), num, T.F(26, "black"),
                    T.TEAL if i < 3 else T.AMBER, tracking=1.0)
        T.paragraph(box, (24, 96), text, T.F(23, "medium"), (214, 226, 245), 344,
                    leading=1.4)
        tracks.append(E.Track(box, x, 412, t0=104.0 + i * 0.7, dur=0.65, dy=34,
                              ease="outquart"))

    closing = E.text_layer(["Everything else — every technique, every theory, every tool —",
                            "sits inside that shape."],
                           T.F(25, "medium"), (200, 214, 238), tracking=0.2, leading=1.4)
    tracks.append(E.Track(closing, 124, 706, t0=112.0, dur=0.65, dy=20))
    C.draw_rule(tracks, 124, 690, 380, T.AMBER, t0=111.0, dur=0.6)

    C.furniture(tracks, "12", MODULE, duration)
    return C.plate_bg(duration), tracks
