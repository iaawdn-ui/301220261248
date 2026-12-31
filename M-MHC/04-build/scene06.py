"""
SCENE 06 — The therapeutic alliance.  (~4:20)

A triangle of beads draws itself, one edge at a time, as the narration names
goals, tasks and bond. When the third edge closes, the centre node ignites:
trust. The triangle then yields to a rupture-and-repair exchange, and finally
to the three traps that quietly erode the alliance.

Timing is expressed as a fraction of the scene duration so the beat map stays
correct whatever the recorded narration measures.
"""
from PIL import Image, ImageDraw, ImageFilter

import common as C
import engine as E
import theme as T

MODULE = "Module 06  ·  The therapeutic alliance"

APEX = (470, 330)
BL = (258, 686)
BR = (682, 686)


def bead_line(tracks, p0, p1, colour, t0, n=18, r=3, gap=0.032, alpha=225):
    for i in range(n):
        p = i / (n - 1)
        x = p0[0] + (p1[0] - p0[0]) * p
        y = p0[1] + (p1[1] - p0[1]) * p
        d = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0))
        ImageDraw.Draw(d).ellipse((4, 4, 2 * r + 3, 2 * r + 3), fill=colour + (alpha,))
        tracks.append(E.Track(d, x - r - 4, y - r - 4, t0=t0 + i * gap, dur=0.34,
                              fade="in", out_dur=0.4))


def vertex(colour, label):
    """A labelled node: soft halo, ring, and caption."""
    w = 150
    img = Image.new("RGBA", (w + 60, w + 60), (0, 0, 0, 0))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((30, 30, 30 + w, 30 + w), fill=colour + (48,))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    d.ellipse((30, 30, 30 + w, 30 + w), fill=(11, 20, 48, 246), outline=colour + (255,), width=3)
    f = T.F(23, "black")
    tw = T.text_width(d, label, f, 1.8)
    T.draw_text(d, (30 + w / 2 - tw / 2, 30 + w / 2 - 16), label, f, T.IVORY, tracking=1.8)
    return img


def trust_node():
    r = 78
    img = Image.new("RGBA", (2 * r + 120, 2 * r + 120), (0, 0, 0, 0))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((60, 60, 60 + 2 * r, 60 + 2 * r), fill=T.TEAL + (120,))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(img)
    d.ellipse((60, 60, 60 + 2 * r, 60 + 2 * r), fill=(9, 18, 44, 252), outline=T.TEAL + (255,), width=3)
    f = T.F(25, "black")
    tw = T.text_width(d, "TRUST", f, 2.4)
    T.draw_text(d, (60 + r - tw / 2, 60 + r - 18), "TRUST", f, T.TEAL, tracking=2.4)
    return img


def card(w, h, colour, num, label, body, font_size=22):
    box = C.card(w, h, colour, fill=(13, 23, 50, 222))
    d = ImageDraw.Draw(box)
    T.draw_text(d, (32, 26), num, T.F(20, "black"), colour, tracking=2.6)
    T.draw_text(d, (32, 56), label, T.F(33, "black"), T.IVORY, tracking=1.0)
    d.rectangle((32, 106, w - 32, 108), fill=colour + (105,))
    T.paragraph(box, (32, 124), body, T.F(font_size, "regular"), (206, 219, 240), w - 76,
                leading=1.42)
    return box


def build(duration):
    F_ = lambda f: duration * f
    tracks = []

    tracks.append(E.Track(C.kicker("THE ENGINE OF OUTCOME", T.LAVENDER), 124, 158,
                          t0=0.5, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("THE THERAPEUTIC ALLIANCE", 40), 124, 196, t0=0.65,
                          dur=0.7, dy=26, clip=(110, 176, 790, 250)))

    # ---------------- the triangle ------------------------------------
    edges = [((0.10), APEX, BL, T.LAVENDER), (0.27, BL, BR, T.AMBER), (0.43, BR, APEX, T.TEAL)]
    for f, p0, p1, colour in edges:
        bead_line(tracks, p0, p1, colour, t0=F_(f))
        bead_line(tracks, p0, p1, colour, t0=F_(f) + 0.6, n=6, r=5, gap=0.06, alpha=60)

    for f, pt, colour, label in ((0.10, APEX, T.LAVENDER, "GOALS"),
                                 (0.27, BL, T.AMBER, "TASKS"),
                                 (0.43, BR, T.TEAL, "BOND")):
        v = vertex(colour, label)
        tracks.append(E.Track(v, pt[0] - 105, pt[1] - 105, t0=F_(f) + 0.1, dur=0.55,
                              dy=-16, ease="back"))

    tn = trust_node()
    tracks.append(E.Track(tn, 470 - 138, 560 - 138, t0=F_(0.56), dur=0.75, fade="in",
                          out_dur=0.5))

    # ---------------- three faces -------------------------------------
    w, h = 940, 212
    tri_cards = [
        (0.10, T.LAVENDER, "PART ONE", "Goals",
         "Counsellor and client agree what they are working toward. Unnamed goals make "
         "cooperation feel like incoherence — she wants to sleep, you want insight."),
        (0.27, T.AMBER, "PART TWO", "Tasks",
         "They agree how change will be pursued, and the client finds the tasks credible. "
         "Ask what they make of the idea before you hand them the record sheet."),
        (0.43, T.TEAL, "PART THREE", "Bond",
         "The felt sense of being respected, understood and safe with this particular "
         "person. Not sentimentality — the ground on which truth can be told."),
    ]
    for i, (f, colour, num, label, body) in enumerate(tri_cards):
        y = 236 + i * 244
        tracks.append(E.Track(card(w, h, colour, num, label, body), 820, y, t0=F_(f) + 0.2,
                              dur=0.7, dx=46, ease="outquart",
                              t_out=F_(0.585) + i * 0.08, out_dx=40, out_dur=0.5))

    # ---------------- rupture and repair ------------------------------
    rw, rh = 940, 596
    rup = C.card(rw, rh, T.CORAL, fill=(15, 21, 48, 228))
    d = ImageDraw.Draw(rup)
    T.draw_text(d, (34, 26), "RUPTURE  THEN  REPAIR", T.F(20, "display2"), T.CORAL, tracking=3.4)
    T.draw_text(d, (34, 58), "Session four, and the counsellor has had a hard week",
                T.F(27, "black"), T.IVORY, tracking=0.6)
    d.rectangle((34, 104, rw - 34, 106), fill=T.CORAL + (120,))

    T.draw_text(d, (34, 126), "ADA", T.F(18, "display2"), T.MUTED, tracking=3.0)
    T.paragraph(rup, (34, 152), "\u201cMy mother has been readmitted.\u201d",
                T.F(23, "regular"), (216, 228, 246), rw - 76, leading=1.36)

    T.draw_text(d, (34, 206), "THE COUNSELLOR, THREE SUGGESTIONS LATER", T.F(18, "display2"),
                T.MUTED, tracking=3.0)
    T.paragraph(rup, (34, 232),
                "\u201cSomething shifted just now. I gave you three suggestions in a row, and "
                "you went quiet. I moved too fast, and I think I made you feel like a problem "
                "to be solved rather than a person to be helped. Is that close?\u201d",
                T.F(23, "regular"), (216, 228, 246), rw - 76, leading=1.36)

    d.rectangle((34, 400, rw - 34, 402), fill=T.TEAL + (110,))
    d = ImageDraw.Draw(rup)
    T.draw_text(d, (34, 420), "A REPAIRED RUPTURE CAN LEAVE THE ALLIANCE STRONGER",
                T.F(19, "display2"), T.TEAL, tracking=2.6)
    T.paragraph(rup, (34, 456),
                "Ada learns that this person can notice her and admit error without "
                "collapsing — something she has never learned in her family. Repair is not a "
                "failure of technique. It is the technique.",
                T.F(22, "regular"), (206, 219, 240), rw - 76, leading=1.4)

    tracks.append(E.Track(rup, 820, 236, t0=F_(0.60), dur=0.7, dx=46, ease="outquart",
                          t_out=F_(0.80), out_dx=40, out_dur=0.5))

    # ---------------- telehealth --------------------------------------
    tele = C.card(940, 300, T.LAVENDER, fill=(13, 23, 50, 228))
    d = ImageDraw.Draw(tele)
    T.draw_text(d, (34, 26), "THE ALLIANCE ON A SCREEN", T.F(20, "display2"), T.LAVENDER,
                tracking=3.2)
    T.paragraph(tele, (34, 68),
                "The alliance is a property of a relationship, not of a room. On video there is "
                "no corridor and no offered cup of water, so you compensate deliberately: look "
                "into the camera, name the distance out loud, open with ordinary human greeting, "
                "and confirm at the end that the person is not being left in a hard place.",
                T.F(23, "regular"), (210, 223, 242), 870, leading=1.42)
    tracks.append(E.Track(tele, 820, 236, t0=F_(0.83), dur=0.7, dx=46, ease="outquart"))

    # ---------------- traps -------------------------------------------
    traps = [("THE RESCUER", "Care becomes a need to be needed"),
             ("THE FLATTERER", "Conflict avoided, so it is never survived"),
             ("BOUNDARY CREEP", "Longer messages, later sessions, friendship")]
    for i, (name, note) in enumerate(traps):
        tw_ = 940
        box = C.card(tw_, 90, T.CORAL, fill=(13, 23, 50, 214), radius=14)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (32, 32), name, T.F(20, "black"), T.CORAL, tracking=2.4)
        T.draw_text(d, (322, 34), note, T.F(20, "regular"), (204, 217, 238), tracking=0.2)
        tracks.append(E.Track(box, 820, 566 + i * 106, t0=F_(0.87) + i * 0.45, dur=0.55,
                              dy=16, out_dur=0.4))

    C.furniture(tracks, "06", MODULE, duration, colour=T.LAVENDER)
    return C.plate_bg(duration), tracks
