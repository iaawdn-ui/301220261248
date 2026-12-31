"""
SCENE 10 — Crisis, risk and safety planning.  (~4:20)

Four movements: the questions we must learn to ask plainly, the factors that
raise severity, a safety plan that assembles from the bottom up, and the duties
that surround the crisis (means, law, follow-up).
"""
from PIL import Image, ImageDraw

import common as C
import engine as E
import theme as T

MODULE = "Module 10  ·  Crisis and safety"

QUESTIONS = [
    "Have you been thinking about ending your life?",
    "Have you thought about how you would do it?",
    "Have you ever tried?  When was the last time?",
    "Do you have a plan, and are the means nearby?",
    "How long have you been thinking this way?",
    "What has kept you going so far?",
]

SEVERITY = [
    ("IDEATION WITH INTENT AND PLAN", T.CORAL),
    ("ACCESS TO LETHAL MEANS", T.CORAL),
    ("A PREVIOUS ATTEMPT", T.AMBER),
    ("HOPELESSNESS WITH WITHDRAWAL", T.AMBER),
    ("RECENT LOSS, OR SUBSTANCE USE", T.LAVENDER),
    ("IMPULSIVITY, AND NO HELP SOUGHT", T.LAVENDER),
]

PLAN_ROWS = [
    ("01", "MY WARNING SIGNS", "What I notice in myself before the wave arrives"),
    ("02", "THINGS I CAN DO ALONE", "Steps that settle me, written in my own words"),
    ("03", "PEOPLE AND PLACES", "Where I can go that takes the edge off"),
    ("04", "PEOPLE I TRUST", "Names and numbers, not intentions"),
    ("05", "PROFESSIONALS, ANY HOUR", "Crisis lines, clinic, emergency number"),
    ("06", "KEEPING THE MEANS AWAY", "What leaves the house, and who holds it"),
]


def build(duration):
    F_ = lambda f: duration * f
    tracks = []

    tracks.append(E.Track(C.kicker("READ THIS SECTION TWICE", T.CORAL), 124, 130, t0=0.5,
                          dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("CRISIS, RISK AND SAFETY", 40), 124, 166, t0=0.65,
                          dur=0.7, dy=26, clip=(110, 148, 1180, 216)))

    # ---------------- act one: direct enquiry --------------------------
    ask = C.card(1644, 470, T.CORAL, fill=(15, 22, 50, 232))
    d = ImageDraw.Draw(ask)
    T.draw_text(d, (34, 26), "ASK PLAINLY.  ASKING DOES NOT PLANT THE IDEA.",
                T.F(20, "display2"), T.CORAL, tracking=2.8)
    d.rectangle((34, 68, 1610, 69), fill=T.CORAL + (110,))
    for i, q in enumerate(QUESTIONS):
        col = i % 2
        row = i // 2
        x = 34 + col * 800
        y = 96 + row * 108
        T.draw_text(d, (x, y), "\u2014", T.F(22, "black"), T.CORAL, tracking=0)
        T.paragraph(ask, (x + 34, y - 2), q, T.F(24, "medium"), (216, 228, 246), 700,
                    leading=1.3)
    T.draw_text(d, (34, 424), "Many clients report relief when someone finally asks them properly.",
                T.F(20, "medium"), (168, 186, 216), tracking=0.2)
    tracks.append(E.Track(ask, 124, 254, t0=F_(0.045), dur=0.75, dy=34, ease="outquart",
                          t_out=F_(0.315), out_dy=-28, out_dur=0.5))

    # ---------------- act two: severity --------------------------------
    sev_head = E.text_layer(["SEVERITY IS A DIRECTION, NOT A YES OR NO"],
                            T.F(19, "display2"), T.AMBER, tracking=3.0)
    tracks.append(E.Track(sev_head, 124, 246, t0=F_(0.335), dur=0.6, dy=16,
                          t_out=F_(0.495), out_dy=-16, out_dur=0.4))

    for i, (label, colour) in enumerate(SEVERITY):
        w = 1644
        y = 300 + i * 78
        bar = Image.new("RGBA", (w, 66), (0, 0, 0, 0))
        d = ImageDraw.Draw(bar)
        d.rounded_rectangle((0, 0, w - 1, 62), 12, fill=(14, 25, 55, 216))
        d.rounded_rectangle((0, 0, 9, 62), 4, fill=colour + (255,))
        T.draw_text(d, (40, 18), label, T.F(22, "black"), T.IVORY, tracking=1.6)
        tracks.append(E.Track(bar, 124, y, t0=F_(0.35 + i * 0.024), dur=0.55, dx=-34,
                              ease="outquart", t_out=F_(0.495), out_dx=-26, out_dur=0.4))

    caveat = C.card(1644, 92, T.LAVENDER, fill=(13, 24, 52, 226), radius=14)
    d = ImageDraw.Draw(caveat)
    T.draw_text(d, (30, 20), "BUT A CHECKLIST NEVER REPLACES THE PERSON",
                T.F(18, "display2"), T.LAVENDER, tracking=2.8)
    T.paragraph(caveat, (30, 50),
                "Tools support judgement; they never replace it. The score you write is not "
                "the assessment you make.", T.F(20, "regular"), (206, 219, 240), 1560,
                leading=1.2)
    tracks.append(E.Track(caveat, 124, 780, t0=F_(0.44), dur=0.6, dy=22,
                          t_out=F_(0.495), out_dy=-18, out_dur=0.4))

    # ---------------- act three: the safety plan ------------------------
    head = E.text_layer(["SAFETY PLANNING  \u00b7  WHAT THEY CAN DO, IN THE ORDER THEY WILL DO IT"],
                        T.F(19, "display2"), T.TEAL, tracking=2.6)
    tracks.append(E.Track(head, 124, 240, t0=F_(0.515), dur=0.6, dy=16,
                          t_out=F_(0.80), out_dy=-16, out_dur=0.4))

    for i, (num, label, note) in enumerate(PLAN_ROWS):
        # assembled from the bottom up: last row lands first
        order = len(PLAN_ROWS) - 1 - i
        w, h = 1644, 82
        row = Image.new("RGBA", (w, h + 14), (0, 0, 0, 0))
        d = ImageDraw.Draw(row)
        d.rounded_rectangle((0, 0, w - 1, h), 12, fill=(14, 26, 56, 224),
                            outline=(T.TEAL if order == 0 else (90, 130, 190)) + (70,), width=1)
        d.rounded_rectangle((0, 0, 8, h), 4, fill=(T.TEAL if order == 0 else T.LAVENDER) + (255,))
        T.draw_text(d, (34, 26), num, T.F(20, "black"),
                    T.TEAL if order == 0 else T.LAVENDER, tracking=2.2)
        T.draw_text(d, (98, 24), label, T.F(21, "black"), T.IVORY, tracking=1.6)
        T.draw_text(d, (620, 28), note, T.F(19, "regular"), (188, 204, 232), tracking=0.2)
        tracks.append(E.Track(row, 124, 292 + i * 94, t0=F_(0.53 + (5 - i) * 0.018),
                              dur=0.55, dy=24, ease="outquart", t_out=F_(0.80), out_dy=-18,
                              out_dur=0.4))

    foot = E.text_layer(["Written by the client, in the client's language, and reviewed."],
                        T.F(20, "medium"), (170, 188, 218), tracking=0.2)
    tracks.append(E.Track(foot, 124, 894, t0=F_(0.70), dur=0.6, dy=14,
                          t_out=F_(0.80), out_dy=-14, out_dur=0.4))

    # ---------------- act four: the duties -----------------------------
    duties = [
        ("THE LAW COMES FIRST", T.AMBER,
         "Know your statute and your agency protocol before the crisis, not during it. Learn "
         "the emergency numbers. Then tell the client early where the limits sit."),
        ("MEANS, IN THE SHORT TERM", T.CORAL,
         "Reducing access to the most lethal method available is one of the most effective "
         "things a family can do \u2014 handled with respect, without shame, as a collaboration."),
        ("THE NEXT CHAPTER", T.TEAL,
         "Crisis care is not finished when the danger drops. Agree who follows up, when, and "
         "how. Write it down. Then look after yourself, because risk carried alone burns out."),
    ]
    for i, (head_t, colour, body) in enumerate(duties):
        w, h = 528, 340
        box = C.card(w, h, colour, fill=(13, 24, 52, 226), radius=16)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (28, 26), f"0{i + 1}", T.F(18, "display2"), colour, tracking=2.6)
        T.paragraph(box, (28, 58), head_t, T.F(24, "black"), T.IVORY, w - 60, leading=1.2)
        d.rectangle((28, 132, w - 28, 133), fill=colour + (95,))
        T.paragraph(box, (28, 150), body, T.F(20, "regular"), (204, 217, 240), w - 58,
                    leading=1.42)
        tracks.append(E.Track(box, 124 + i * 552, 292, t0=F_(0.83 + i * 0.04), dur=0.66,
                              dy=34, ease="outquart"))

    C.furniture(tracks, "10", MODULE, duration, colour=T.CORAL)
    return C.plate_bg(duration), tracks
