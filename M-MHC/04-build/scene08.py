"""
SCENE 08 — Assessment, case formulation and diagnosis.  (~4:20)

Five lenses of the biopsychosocial interview stack down the left; the 4-P
formulation builds in a quadrant on the right; the scene closes on what a
diagnosis is and is not.
"""
from PIL import Image, ImageDraw

import common as C
import engine as E
import theme as T

MODULE = "Module 08  ·  Assessment and formulation"

LENSES = [
    ("01", "BIOLOGICAL", T.TEAL,
     "Sleep, appetite, energy, pain, medication, substances, family history of illness."),
    ("02", "PSYCHOLOGICAL", T.LAVENDER,
     "Mood, anxiety, beliefs, coping style, trauma history, self-concept, meaning."),
    ("03", "SOCIAL", T.AMBER,
     "Work, money, housing, family roles, caregiving, isolation, education, legal strain."),
    ("04", "CULTURAL", (255, 140, 150),
     "Identity, language, migration, community, stigma, and what help means here."),
    ("05", "RISK", T.CORAL,
     "Harm to self, harm to others, safeguarding, and the protective factors around it."),
]

PS = [
    ("PREDISPOSING", T.LAVENDER, "What made this person vulnerable before the problem began.",
     "Ada: a mother who was never pleased, and a childhood spent being useful."),
    ("PRECIPITATING", T.AMBER, "What tipped the system in the weeks before they called.",
     "Ada: her mother's admission to hospital, three weeks before she telephoned."),
    ("PERPETUATING", T.CORAL, "What keeps it going now, including our own arrangement.",
     "Ada: she apologises, the counsellor reassures, and the pattern quietly survives."),
    ("PROTECTIVE", T.TEAL, "What is already holding them, and can be strengthened today.",
     "Ada: a marriage she can speak inside, a community she belongs to, work she is good at."),
]


def lens_row(num, name, colour, body):
    box = C.card(650, 112, colour, fill=(12, 22, 48, 218), radius=16)
    d = ImageDraw.Draw(box)
    T.draw_text(d, (26, 20), num, T.F(16, "display2"), colour, tracking=2.4)
    T.draw_text(d, (62, 16), name, T.F(23, "black"), T.IVORY, tracking=1.6)
    T.paragraph(box, (26, 54), body, T.F(17, "medium"), (198, 212, 236), 596, leading=1.32)
    return box


def p_card(label, colour, body, example):
    box = C.card(492, 236, colour, fill=(13, 23, 50, 222))
    d = ImageDraw.Draw(box)
    T.draw_text(d, (28, 26), label, T.F(19, "display2"), colour, tracking=2.6)
    d.rectangle((28, 66, 464, 68), fill=colour + (105,))
    T.paragraph(box, (28, 84), body, T.F(22, "regular"), (212, 225, 243), 440, leading=1.36)
    d = ImageDraw.Draw(box)
    d.rectangle((28, 156, 464, 157), fill=(255, 255, 255, 44))
    T.paragraph(box, (28, 172), example, T.F(18, "medium"), (172, 190, 220), 440,
                leading=1.3)
    return box


def build(duration):
    F_ = lambda f: duration * f
    tracks = []

    tracks.append(E.Track(C.kicker("BEFORE YOU TREAT, YOU MUST SEE", T.TEAL), 124, 130,
                          t0=0.5, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("ASSESSMENT AND FORMULATION", 40), 124, 166, t0=0.65,
                          dur=0.7, dy=26, clip=(110, 148, 1180, 216)))

    # ---------------- five lenses -------------------------------------
    for i, (num, name, colour, body) in enumerate(LENSES):
        tracks.append(E.Track(lens_row(num, name, colour, body), 124, 236 + i * 128,
                              t0=F_(0.05 + i * 0.085), dur=0.62, dx=-40, ease="outquart",
                              t_out=F_(0.835), out_dx=-30, out_dur=0.45))

    lbl = E.text_layer(["THE FIVE LENSES OF THE BIOPSYCHOSOCIAL INTERVIEW"],
                       T.F(17, "display2"), T.MUTED, tracking=2.6)
    tracks.append(E.Track(lbl, 124, 906, t0=F_(0.47), dur=0.6, dy=14,
                          t_out=F_(0.835), out_dy=-14, out_dur=0.4))

    # ---------------- 4 P formulation ----------------------------------
    for i, (label, colour, body, example) in enumerate(PS):
        x = 780 + (i % 2) * 516
        y = 236 + (i // 2) * 258
        tracks.append(E.Track(p_card(label, colour, body, example), x, y, t0=F_(0.50 + i * 0.055),
                              dur=0.62, dy=34, ease="outquart",
                              t_out=F_(0.835), out_dy=-26, out_dur=0.45))

    # ---------------- diagnosis -----------------------------------------
    dx = C.card(1016, 300, T.AMBER, fill=(13, 23, 50, 226))
    d = ImageDraw.Draw(dx)
    T.draw_text(d, (30, 26), "A DIAGNOSIS IS A TOOL, NOT A PERSON", T.F(20, "display2"),
                T.AMBER, tracking=2.8)
    T.paragraph(dx, (30, 66),
                "Classification systems give us a shared language, a route to funding, and a "
                "signal to other clinicians. They do not tell you what this person needs on "
                "Tuesday morning. Formulation tells you that.",
                T.F(22, "regular"), (210, 223, 242), 950, leading=1.42)
    d = ImageDraw.Draw(dx)
    d.rectangle((30, 196, 986, 198), fill=T.AMBER + (110,))
    T.draw_text(d, (30, 216), "Two people, one label, two entirely different plans.",
                T.F(25, "black"), T.IVORY, tracking=0.4)
    T.draw_text(d, (30, 258), "The label opens the door. The formulation does the work.",
                T.F(20, "medium"), (200, 214, 238), tracking=0.2)
    tracks.append(E.Track(dx, 780, 268, t0=F_(0.86), dur=0.7, dy=30, ease="outquart"))

    C.furniture(tracks, "08", MODULE, duration, colour=T.TEAL)
    return C.plate_bg(duration), tracks
