"""
SCENE 07 — Core counseling skills.  (~6:10)

Nine skills arrive as a grid of cards, a moving halo marking the one the
narration is on, then the whole grid yields to a worked four-beat exchange and
to two working habits. Motion: translation and opacity only.
"""
from PIL import Image, ImageDraw, ImageFilter

import common as C
import engine as E
import theme as T

MODULE = "Module 07  ·  Core counseling skills"

SKILLS = [
    ("01", "ATTENDING", "Body, eyes and attention in the room",
     "Open posture, angled toward the client, pace a fraction slower. Phone nowhere near."),
    ("02", "ACTIVE LISTENING", "Hearing enough to understand",
     "Track content, emotion and meaning: what is not said, where energy rises, what repeats."),
    ("03", "PARAPHRASING", "Restating the essence",
     "Fewer words, your own language, no interpretation. \u201cHave I understood?\u201d"),
    ("04", "REFLECTING FEELING", "Naming the emotion",
     "Offer it, do not assert it. An offered reflection invites correction."),
    ("05", "SUMMARISING", "Holding the session together",
     "Here is the ground covered, here is what mattered most, here is where we are."),
    ("06", "QUESTIONING", "The most misused tool",
     "Two open questions to every closed one. One question per two minutes at most."),
    ("07", "IMMEDIACY", "Naming the present moment",
     "\u201cI notice you smile each time we touch on your father.\u201d Not confrontation."),
    ("08", "CONFRONTATION", "Naming a discrepancy, gently",
     "\u201cYou say you are fine, and your hands are shaking.\u201d Always with warmth."),
    ("09", "SILENCE", "The skill no list puts first",
     "Five or ten seconds, steady face. The discomfort is almost always yours."),
]

W, H = 534, 172
X0, Y0 = 124, 232
PX, PY = 555, 192


def halo(size, colour, radius=18):
    img = Image.new("RGBA", (size[0] + 36, size[1] + 36), (0, 0, 0, 0))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).rounded_rectangle((18, 18, 18 + size[0], 18 + size[1]), radius,
                                         fill=colour + (52,))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(20)))
    ImageDraw.Draw(img).rounded_rectangle((18, 18, 18 + size[0], 18 + size[1]), radius,
                                          outline=colour + (240,), width=2)
    return img


def skill_card(num, name, sub, use, colour):
    box = C.card(W, H, colour, fill=(12, 22, 48, 214))
    d = ImageDraw.Draw(box)
    T.draw_text(d, (26, 20), num, T.F(17, "display2"), colour, tracking=2.6)
    T.draw_text(d, (72, 16), name, T.F(25, "black"), T.IVORY, tracking=1.4)
    T.draw_text(d, (26, 54), sub, T.F(18, "semibold"), (168, 186, 216), tracking=0.4)
    d.rectangle((26, 84, W - 26, 85), fill=colour + (90,))
    T.paragraph(box, (26, 98), use, T.F(18, "regular"), (200, 214, 238), W - 56, leading=1.34)
    return box


def build(duration):
    F_ = lambda f: duration * f
    tracks = []

    tracks.append(E.Track(C.kicker("THE VISIBLE CRAFT", T.AMBER), 124, 130, t0=0.5,
                          dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("CORE COUNSELING SKILLS", 40), 124, 166, t0=0.65,
                          dur=0.7, dy=26, clip=(110, 148, 1250, 216)))
    tracks.append(E.Track(E.text_layer(
        ["They look simple. They take years to make automatic."],
        T.F(21, "medium"), (196, 212, 238), tracking=0.4), 124, 214, t0=0.95, dur=0.6, dy=14))

    # ---------------- grid --------------------------------------------
    for i, (num, name, sub, use) in enumerate(SKILLS):
        cx = X0 + (i % 3) * PX
        cy = Y0 + (i // 3) * PY + 22
        colour = T.TEAL if i % 3 == 0 else (T.AMBER if i % 3 == 1 else T.LAVENDER)
        t_in = F_(0.075 + i * 0.076)
        tracks.append(E.Track(skill_card(num, name, sub, use, colour), cx, cy,
                              t0=t_in, dur=0.62, dy=30, ease="outquart",
                              t_out=F_(0.835), out_dy=-24, out_dur=0.45))
        tracks.append(E.Track(halo((W, H), colour, 20), cx - 18, cy - 18, t0=t_in + 0.05,
                              dur=0.5, fade="in", t_out=t_in + 0.05 + duration * 0.076,
                              out_dur=0.4, out_dy=0))

    # ---------------- silence, then use of self ------------------------
    strip = C.card(1644, 104, T.TEAL, fill=(12, 22, 48, 222))
    d = ImageDraw.Draw(strip)
    T.draw_text(d, (30, 24), "AND ONE MORE", T.F(18, "display2"), T.TEAL, tracking=2.8)
    T.paragraph(strip, (30, 54),
                "Use of self: your irritation, your sleepiness, your wish to rescue are data "
                "about the interview \u2014 bring them to supervision, not to the client.",
                T.F(21, "regular"), (206, 219, 240), 1560, leading=1.2)
    tracks.append(E.Track(strip, X0, 828, t0=F_(0.80), dur=0.65, dy=26, ease="outquart",
                          t_out=F_(0.90), out_dy=-20, out_dur=0.45))

    # ---------------- worked exchange ---------------------------------
    panel = C.card(1644, 560, T.LAVENDER, fill=(13, 23, 50, 228))
    d = ImageDraw.Draw(panel)
    T.draw_text(d, (34, 26), "THE SAME MOMENT, TWICE", T.F(20, "display2"), T.LAVENDER,
                tracking=3.2)
    T.draw_text(d, (34, 58), "A parent: \u201cEverything I try makes it worse.\u201d",
                T.F(26, "black"), T.IVORY, tracking=0.5)
    d.rectangle((34, 104, panel.width - 34, 106), fill=T.LAVENDER + (110,))

    rows = [
        ("MECHANICAL", (150, 160, 200), T.CORAL,
         "\u201cI understand. You feel frustrated, and you are parenting a child who is "
         "struggling.\u201d  Correct words, nothing moved."),
        ("ACCURATE", T.LAVENDER, T.TEAL,
         "\u201cYou are carrying something very heavy, and the hardest part sounds like not "
         "knowing how you come across in your child's life.\u201d  With a slower voice."),
        ("WHAT IT DID", T.IVORY, T.AMBER,
         "The parent stopped performing. It was then, not before, that they sat still and the "
         "work could begin."),
    ]
    for i, (tag, tag_col, bar, text) in enumerate(rows):
        y = 128 + i * 142
        d.rectangle((34, y, 40, y + 96), fill=bar + (255,))
        T.draw_text(d, (62, y + 2), tag, T.F(18, "display2"), tag_col, tracking=2.8)
        T.paragraph(panel, (62, y + 30), text, T.F(22, "regular"), (208, 221, 241), 1500,
                    leading=1.36)
    tracks.append(E.Track(panel, X0, 232, t0=F_(0.856), dur=0.7, dy=34, ease="outquart",
                          t_out=F_(0.955), out_dy=-26, out_dur=0.45))

    # ---------------- two habits --------------------------------------
    habits = [
        ("01", "RECORD YOUR OWN PRACTICE, WITH CONSENT",
         "Watch it back with the sound off, then with the sound on. Count your interruptions."),
        ("02", "WRITE DOWN YOUR INTERNAL COMMENTARY",
         "What you were thinking while they spoke is the most honest transcript you will get."),
    ]
    for i, (num, head, body) in enumerate(habits):
        box = C.card(812, 210, T.AMBER, fill=(12, 22, 48, 220))
        d = ImageDraw.Draw(box)
        T.draw_text(d, (28, 24), num, T.F(18, "display2"), T.AMBER, tracking=2.8)
        T.draw_text(d, (28, 52), head, T.F(21, "black"), T.IVORY, tracking=1.2)
        d.rectangle((28, 88, 784, 90), fill=T.AMBER + (95,))
        T.paragraph(box, (28, 106), body, T.F(21, "regular"), (204, 217, 238), 756,
                    leading=1.38)
        tracks.append(E.Track(box, X0 + i * 832, 372, t0=F_(0.965) + i * 0.5,
                              dur=0.6, dy=28, ease="outquart"))

    C.furniture(tracks, "07", MODULE, duration, colour=T.AMBER)
    return C.plate_bg(duration), tracks
