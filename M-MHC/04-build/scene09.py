"""
SCENE 09 — Ethics, law and multicultural competence.  (~5:20)

Four pillars rise to carry a lintel marked Public Trust. The frame then hands
over to concrete safeguards, to a genuine dilemma with no cheap answer, to the
decision sequence professionals use instead of instinct, and finally to the
cultural ground the pillars stand on.
"""
from PIL import Image, ImageDraw

import common as C
import engine as E
import theme as T

MODULE = "Module 09  ·  Ethics, law and culture"

CORAL_SOFT = (255, 138, 138)

PILLARS = [
    ("01", "AUTONOMY", "The client decides their own life. We do not decide for people, "
                       "even when we are sure we know better.", T.CORAL),
    ("02", "BENEFICENCE", "Act in the client's genuine interest, not merely the convenient "
                          "interest of the moment.", T.AMBER),
    ("03", "NON-MALEFICENCE", "Do no harm: careful pacing, honest limits, and knowing when "
                              "not to speak.", CORAL_SOFT),
    ("04", "JUSTICE", "Fairness asks who reaches this care, and who has been historically "
                      "kept out of it.", (255, 196, 130)),
]

SAFEGUARDS = [
    ("INFORMED CONSENT", "Method, limits of confidentiality, cost, schedule, and the right "
                         "to end it."),
    ("CONFIDENTIALITY", "What is said in the room stays there \u2014 and the limits are named "
                        "before they speak."),
    ("COMPETENCE", "Work inside your training, keep it current, and seek supervision."),
    ("BOUNDARIES", "No dual relationships, no romantic involvement, careful management of "
                   "gifts, touch and money."),
    ("RECORDS", "Accurate, secure, access-controlled \u2014 and never speculation dressed as "
                "fact."),
]

STEPS = [
    ("01", "IDENTIFY", "The problem and every party it touches"),
    ("02", "FACTS", "Separate what you know from what you assume"),
    ("03", "PRINCIPLES", "Name the duties and the code that governs you"),
    ("04", "CONSULT", "A professional act, not an admission of failure"),
    ("05", "OPTIONS", "Courses of action and their cost to each party"),
    ("06", "ACT", "Choose, act, and document your reasoning"),
    ("07", "REVIEW", "Look again at what happened, and learn from it"),
]


def pillar(num, name, meaning, colour):
    w, h = 380, 424
    img = C.card(w, h, colour, fill=(14, 25, 55, 224), radius=14, bar=False)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, 10), 5, fill=colour + (255,))
    T.draw_text(d, (30, 38), num, T.F(20, "display2"), colour, tracking=3.0)
    T.draw_text(d, (30, 74), name, T.F(26, "black"), T.IVORY, tracking=1.4)
    d.rectangle((30, 122, w - 30, 124), fill=colour + (110,))
    T.paragraph(img, (30, 146), meaning, T.F(20, "regular"), (206, 219, 240), w - 64,
                leading=1.44)
    return img


def build(duration):
    F_ = lambda f: duration * f
    tracks = []

    tracks.append(E.Track(C.kicker("THE REASON THE PROFESSION EXISTS", T.CORAL), 124, 130,
                          t0=0.5, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("ETHICS, LAW AND CULTURE", 40), 124, 166, t0=0.65,
                          dur=0.7, dy=26, clip=(110, 148, 1150, 216)))

    # ---------------- act one: pillars --------------------------------
    lintel = Image.new("RGBA", (1644, 74), (0, 0, 0, 0))
    d = ImageDraw.Draw(lintel)
    T.panel(lintel, (0, 0, 1643, 70), (14, 26, 58, 236), radius=12, shadow=False)
    d = ImageDraw.Draw(lintel)
    T.draw_text(d, (34, 22), "PUBLIC TRUST", T.F(26, "black"), T.IVORY, tracking=4.2)
    T.draw_text(d, (300, 27), "the lintel carried by four pillars", T.F(20, "medium"),
                (170, 188, 218), tracking=0.4)
    tracks.append(E.Track(lintel, 124, 234, t0=F_(0.045), dur=0.8, dy=-30,
                          ease="outquart", t_out=F_(0.28), out_dy=-30, out_dur=0.5))

    for i, (num, name, meaning, colour) in enumerate(PILLARS):
        tracks.append(E.Track(pillar(num, name, meaning, colour), 124 + i * 416,
                              334, t0=F_(0.05 + i * 0.045), dur=0.85, dy=150,
                              ease="outquart", t_out=F_(0.28 + i * 0.012), out_dy=120,
                              out_dur=0.55))

    # ---------------- act two: safeguards -----------------------------
    head = E.text_layer(["AROUND THE PILLARS, THE CONCRETE SAFEGUARDS"],
                        T.F(19, "display2"), T.CORAL, tracking=3.0)
    tracks.append(E.Track(head, 124, 232, t0=F_(0.30), dur=0.6, dy=16,
                          t_out=F_(0.498), out_dy=-16, out_dur=0.4))

    for i, (name, body) in enumerate(SAFEGUARDS):
        w, h = 316, 252
        box = C.card(w, h, T.CORAL if i % 2 == 0 else T.AMBER, fill=(14, 25, 55, 222),
                     radius=16)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (26, 26), f"0{i + 1}", T.F(17, "display2"),
                    T.CORAL if i % 2 == 0 else T.AMBER, tracking=2.6)
        lines = name.split(" ")
        y = 60
        for ln in lines:
            T.draw_text(d, (26, y), ln, T.F(24, "black"), T.IVORY, tracking=1.2)
            y += 30
        d.rectangle((26, y + 12, w - 26, y + 13), fill=T.CORAL + (90,))
        T.paragraph(box, (26, y + 26), body, T.F(19, "regular"), (202, 216, 240), w - 50,
                    leading=1.36)
        tracks.append(E.Track(box, 124 + i * 332, 292, t0=F_(0.315 + i * 0.035), dur=0.66,
                              dy=34, ease="outquart", t_out=F_(0.498), out_dy=-24,
                              out_dur=0.45))

    # ---------------- act three: the dilemma ---------------------------
    dw, dh = 1644, 470
    dil = C.card(dw, dh, T.AMBER, fill=(14, 24, 52, 230))
    d = ImageDraw.Draw(dil)
    T.draw_text(d, (34, 26), "A DILEMMA WITH NO FREE ANSWER", T.F(20, "display2"), T.AMBER,
                tracking=3.0)
    d.rectangle((34, 68, dw - 34, 69), fill=T.AMBER + (110,))

    col = dw // 2 - 60
    T.draw_text(d, (34, 92), "WHAT ARRIVES", T.F(17, "display2"), T.MUTED, tracking=2.8)
    T.paragraph(dil, (34, 120),
                "A client in his twenties discloses a relationship his traditional family "
                "would never accept, and begs you never to speak of it. Later his father calls, "
                "afraid, because his son has become withdrawn and speaks of hopelessness.",
                T.F(21, "regular"), (212, 225, 243), col, leading=1.4)

    T.draw_text(d, (860, 92), "WHAT YOU NOW HOLD", T.F(17, "display2"), T.MUTED, tracking=2.8)
    holds = ["Your client's confidentiality", "Your client's safety",
             "A family's love and fear", "Your honesty about your own role"]
    for i, htxt in enumerate(holds):
        T.draw_text(d, (860, 124 + i * 34), "\u2014  " + htxt, T.F(20, "medium"),
                    (214, 226, 245), tracking=0.2)

    T.draw_text(d, (34, 330), "WHAT MAKES IT ETHICAL IS NOT A RULE THAT SOLVES IT",
                T.F(18, "display2"), T.TEAL, tracking=2.4)
    T.paragraph(dil, (34, 360),
                "It is a process: you tell the father plainly that you cannot discuss whether "
                "his son is your client; you take the despair seriously; you speak to the son "
                "and, with him wherever possible, plan a route to safety. And you can say why "
                "\u2014 to a supervisor, a board, and yourself.",
                T.F(21, "regular"), (208, 221, 241), dw - 76, leading=1.4)
    tracks.append(E.Track(dil, 124, 260, t0=F_(0.512), dur=0.72, dy=34, ease="outquart",
                          t_out=F_(0.724), out_dy=-26, out_dur=0.45))

    # ---------------- act four: the sequence ---------------------------
    seats = E.text_layer(["A PROCESS, NOT AN INSTINCT"], T.F(19, "display2"), T.TEAL,
                         tracking=3.0)
    tracks.append(E.Track(seats, 124, 236, t0=F_(0.732), dur=0.6, dy=16,
                          t_out=F_(0.875), out_dy=-16, out_dur=0.4))

    for i, (num, name, note) in enumerate(STEPS):
        w, h = 224, 244
        colour = T.TEAL if i % 2 == 0 else T.LAVENDER
        box = C.card(w, h, colour, fill=(14, 25, 55, 220), radius=14)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (24, 24), num, T.F(24, "black"), colour, tracking=1.4)
        d.rectangle((24, 66, w - 24, 67), fill=colour + (95,))
        T.draw_text(d, (24, 80), name, T.F(19, "black"), T.IVORY, tracking=1.6)
        T.paragraph(box, (24, 112), note, T.F(17, "regular"), (198, 213, 238), w - 48,
                    leading=1.34)
        tracks.append(E.Track(box, 124 + i * 235, 292, t0=F_(0.740 + i * 0.016), dur=0.6,
                              dx=-26, ease="outquart", t_out=F_(0.875), out_dx=-20,
                              out_dur=0.42))

    note = C.card(1644, 108, T.LAVENDER, fill=(13, 24, 52, 226), radius=14)
    d = ImageDraw.Draw(note)
    T.draw_text(d, (30, 24), "THE RECORD IS PART OF THE ETHICS", T.F(18, "display2"),
                T.LAVENDER, tracking=2.8)
    T.paragraph(note, (30, 54),
                "If you cannot write down why you chose it, the choice is not yet defensible. "
                "Document, consult, and keep the reasoning where a board could find it.",
                T.F(20, "regular"), (206, 219, 240), 1560, leading=1.24)
    tracks.append(E.Track(note, 124, 596, t0=F_(0.80), dur=0.65, dy=26,
                          t_out=F_(0.878), out_dy=-20, out_dur=0.42))

    # ---------------- act five: culture --------------------------------
    ground = C.card(1644, 400, T.TEAL, fill=(13, 24, 52, 232))
    d = ImageDraw.Draw(ground)
    T.draw_text(d, (34, 26), "CULTURE IS NOT A FIFTH PILLAR. IT IS THE GROUND.",
                T.F(20, "display2"), T.TEAL, tracking=2.6)
    d.rectangle((34, 66, 1610, 67), fill=T.TEAL + (110,))

    quads = [("AWARENESS", "Your own values and biases. Lifelong, never finished."),
             ("KNOWLEDGE", "The client's context, worldview, family and history."),
             ("SKILL", "Adapting how you assess, explain and intervene."),
             ("HUMILITY", "Knowledge becomes a stereotype when it predicts instead of asks.")]
    for i, (name, note) in enumerate(quads):
        x = 34 + i * 396
        T.draw_text(d, (x, 92), name, T.F(19, "display2"), T.LAVENDER, tracking=2.8)
        T.paragraph(ground, (x, 122), note, T.F(19, "regular"), (204, 217, 240), 360,
                    leading=1.38)

    T.draw_text(d, (34, 244), "ADA, IN PRACTICE", T.F(18, "display2"), T.AMBER, tracking=2.8)
    T.paragraph(ground, (34, 274),
                "Her community reads counselling as a family's failure, and her husband's "
                "family would take it as an insult. So the counsellor offers flexible hours, "
                "explains the work in language that does not threaten her identity, and asks "
                "what will happen for her when she leaves. Cultural adaptation, in plain "
                "English, is respect with a plan.",
                T.F(21, "regular"), (208, 221, 241), 1560, leading=1.42)
    tracks.append(E.Track(ground, 124, 300, t0=F_(0.882), dur=0.75, dy=34, ease="outquart"))

    C.furniture(tracks, "09", MODULE, duration, colour=T.CORAL)
    return C.plate_bg(duration), tracks
