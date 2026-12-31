"""
SCENE 11 — Supervision, professional growth and self-care.  (~4:15)

Supervision is defined against what it is not, the road to licensure is walked
as a rising stair, the four attentions of self-care light in turn, and the
scene closes on the three doors burnout comes through.
"""
from PIL import Image, ImageDraw, ImageFilter

import common as C
import engine as E
import theme as T

MODULE = "Module 11  ·  Supervision and self-care"

ROAD = [
    ("01", "ACCREDITED DEGREE", "A programme that has been examined against a standard."),
    ("02", "SUPERVISED HOURS", "Real clients, with a qualified eye over your shoulder."),
    ("03", "COMPETENCY EXAM", "Proving the knowledge, not only attending the lectures."),
    ("04", "LICENSURE", "A protected title, and a public promise attached to it."),
    ("05", "RENEWAL, CPD", "Every cycle, because the field moves whether you do or not."),
]

ATTENTIONS = [
    ("THE BODY", T.TEAL, "Sleep, movement, food, rest. Not accessories to competence \u2014 "
                         "the instrument itself."),
    ("THE MIND", T.LAVENDER, "Supervision, reflection, peer support, and time away from "
                             "other people's problems."),
    ("THE HEART", T.AMBER, "Relationships in which you are not the helper. Many of us find "
                           "this harder than it sounds."),
    ("MEANING", T.CORAL, "Remembering why you chose this, before the administrivia gets "
                         "louder than the reason."),
]


def halo(w, h, colour, radius=18):
    img = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    gl = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    ImageDraw.Draw(gl).rounded_rectangle((20, 20, 20 + w, 20 + h), radius, fill=colour + (56,))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(22)))
    ImageDraw.Draw(img).rounded_rectangle((20, 20, 20 + w, 20 + h), radius,
                                          outline=colour + (240,), width=2)
    return img


def build(duration):
    F_ = lambda f: duration * f
    tracks = []

    tracks.append(E.Track(C.kicker("HOW COMPETENCE ACTUALLY GROWS", T.LAVENDER), 124, 130,
                          t0=0.5, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("SUPERVISION AND SELF-CARE", 40), 124, 166, t0=0.65,
                          dur=0.7, dy=26, clip=(110, 148, 1200, 216)))

    # ---------------- act one: what supervision is ----------------------
    sup = C.card(1644, 360, T.LAVENDER, fill=(13, 24, 52, 230))
    d = ImageDraw.Draw(sup)
    T.draw_text(d, (34, 26), "CLINICAL SUPERVISION", T.F(20, "display2"), T.LAVENDER,
                tracking=3.2)
    d.rectangle((34, 66, 1610, 67), fill=T.LAVENDER + (110,))
    T.draw_text(d, (34, 92), "WHAT IT IS NOT", T.F(17, "display2"), T.CORAL, tracking=2.8)
    for i, t_ in enumerate(["A lesson", "A report on your adequacy", "An examination"]):
        T.draw_text(d, (34, 122 + i * 36), "\u2014  " + t_, T.F(21, "regular"),
                    (196, 210, 236), tracking=0.2)
    T.draw_text(d, (430, 92), "WHAT IT IS", T.F(17, "display2"), T.TEAL, tracking=2.8)
    for i, t_ in enumerate(["A formal, boundaried relationship",
                            "A place to think about your work",
                            "An instrument of practice, not a verdict"]):
        T.draw_text(d, (430, 122 + i * 36), "\u2014  " + t_, T.F(21, "medium"),
                    (214, 226, 245), tracking=0.2)
    T.draw_text(d, (34, 250), "THE MOST DANGEROUS COUNSELLOR IN ANY AGENCY",
                T.F(18, "display2"), T.AMBER, tracking=2.6)
    T.paragraph(sup, (34, 280),
                "Is the one who has stopped telling their supervisor what is actually happening "
                "in their sessions. The most reliable predictor of developing competence is not "
                "the years you work. It is the quality of the supervision you receive inside "
                "those years.", T.F(22, "regular"), (208, 221, 241), 1560, leading=1.42)
    tracks.append(E.Track(sup, 124, 252, t0=F_(0.04), dur=0.72, dy=34, ease="outquart",
                          t_out=F_(0.265), out_dy=-28, out_dur=0.5))

    # ---------------- act two: the road ---------------------------------
    road_head = E.text_layer(["THE ROAD, AND THE IDENTITY SHIFT NOBODY SCHEDULES"],
                             T.F(19, "display2"), T.TEAL, tracking=2.8)
    tracks.append(E.Track(road_head, 124, 240, t0=F_(0.285), dur=0.6, dy=16,
                          t_out=F_(0.495), out_dy=-16, out_dur=0.4))

    for i, (num, name, note) in enumerate(ROAD):
        x = 124 + i * 332
        base_y = 330
        w, h = 300, 190
        box = C.card(w, h, T.TEAL if i % 2 == 0 else T.LAVENDER, fill=(14, 25, 55, 222),
                     radius=14)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (24, 22), num, T.F(17, "display2"), T.TEAL if i % 2 == 0 else T.LAVENDER,
                    tracking=2.6)
        T.paragraph(box, (24, 52), name, T.F(22, "black"), T.IVORY, w - 44, leading=1.15)
        d.rectangle((24, 106, w - 24, 107), fill=(255, 255, 255, 60))
        T.paragraph(box, (24, 120), note, T.F(17, "regular"), (198, 213, 238), w - 44,
                    leading=1.3)
        tracks.append(E.Track(box, x, base_y, t0=F_(0.30 + i * 0.032), dur=0.66, dy=40,
                              ease="outquart", t_out=F_(0.495), out_dy=-24, out_dur=0.45))

    shift = C.card(1644, 104, T.AMBER, fill=(13, 24, 52, 226), radius=14)
    d = ImageDraw.Draw(shift)
    T.draw_text(d, (30, 22), "STUDENT  \u00b7  CLINICIAN  \u00b7  COLLEAGUE", T.F(18, "display2"),
                T.AMBER, tracking=3.0)
    T.paragraph(shift, (30, 52),
                "You begin learning techniques, you become someone trusted with a person's inner "
                "life, and if you stay well you end up guarding the standard you were once "
                "examined against.", T.F(20, "regular"), (206, 219, 240), 1560, leading=1.24)
    tracks.append(E.Track(shift, 124, 586, t0=F_(0.44), dur=0.6, dy=22,
                          t_out=F_(0.495), out_dy=-18, out_dur=0.4))

    # ---------------- act three: the four attentions ---------------------
    wheel_head = E.text_layer(["SELF-CARE IS NOT BUBBLE BATHS. IT IS THE MAINTENANCE OF THE "
                               "INSTRUMENT."], T.F(19, "display2"), T.LAVENDER, tracking=2.4)
    tracks.append(E.Track(wheel_head, 124, 240, t0=F_(0.515), dur=0.6, dy=16,
                          t_out=F_(0.855), out_dy=-16, out_dur=0.4))

    for i, (name, colour, note) in enumerate(ATTENTIONS):
        w, h = 810, 290
        x = 124 + (i % 2) * 834
        y = 300 + (i // 2) * 316
        box = C.card(w, h, colour, fill=(13, 24, 52, 228), radius=18)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (34, 30), name, T.F(27, "black"), T.IVORY, tracking=2.2)
        d.rectangle((34, 80, w - 34, 82), fill=colour + (120,))
        T.paragraph(box, (34, 100), note, T.F(22, "regular"), (206, 219, 240), w - 74,
                    leading=1.44)
        t_in = F_(0.545 + i * 0.07)
        tracks.append(E.Track(box, x, y, t0=t_in, dur=0.66, dy=34, ease="outquart",
                              t_out=F_(0.855), out_dy=-24, out_dur=0.42))
        tracks.append(E.Track(halo(w, h, colour, 20), x - 20, y - 20, t0=t_in + 0.06,
                              dur=0.5, fade="in", t_out=t_in + 0.06 + duration * 0.07,
                              out_dur=0.4, out_dy=0))

    # ---------------- act four: burnout --------------------------------
    doors_head = E.text_layer(["BURNOUT COMES THROUGH THREE DOORS"],
                              T.F(19, "display2"), T.CORAL, tracking=3.0)
    tracks.append(E.Track(doors_head, 124, 246, t0=F_(0.875), dur=0.6, dy=16))

    doors = [("EXHAUSTION", "Tired in a way a weekend does not repair"),
             ("CYNICISM", "The quiet arrival of \u201cthey are all the same\u201d"),
             ("INEFFECTIVENESS", "The growing sense that nothing you do lands")]
    for i, (name, note) in enumerate(doors):
        w, h = 528, 150
        box = C.card(w, h, T.CORAL, fill=(14, 24, 52, 226), radius=14)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (28, 26), name, T.F(24, "black"), T.CORAL, tracking=2.0)
        d.rectangle((28, 70, w - 28, 71), fill=T.CORAL + (90,))
        T.paragraph(box, (28, 86), note, T.F(19, "regular"), (202, 216, 240), w - 56,
                    leading=1.32)
        tracks.append(E.Track(box, 124 + i * 552, 292, t0=F_(0.885 + i * 0.022), dur=0.6,
                              dy=28, ease="outquart"))

    close = C.card(1644, 128, T.TEAL, fill=(13, 24, 52, 228), radius=14)
    d = ImageDraw.Draw(close)
    T.draw_text(d, (30, 22), "AND ONE MORE THING, WHICH NOBODY PUTS IN THE TEXTBOOKS",
                T.F(18, "display2"), T.TEAL, tracking=2.6)
    T.paragraph(close, (30, 52),
                "You will change. Your own family patterns will become visible, your own losses "
                "will be touched. That is not a side effect of training \u2014 that is training. "
                "You will emerge not simply knowing more, but different, and choosing to remain "
                "teachable.", T.F(20, "regular"), (206, 219, 240), 1560, leading=1.24)
    tracks.append(E.Track(close, 124, 496, t0=F_(0.925), dur=0.7, dy=26, ease="outquart"))

    C.furniture(tracks, "11", MODULE, duration, colour=T.LAVENDER)
    return C.plate_bg(duration), tracks
