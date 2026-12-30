"""
SCENE 02 — What mental health counseling is, and what it is not.  (~5:25)

Beat A  0.8s    working definition, the two "nots", the case of Ada
Beat B  90s     the whole-person wheel + six defining attributes
Beat C 176s     IT IS / IT IS NOT contrast
Beat D 255s     the five helping professions, scope and boundary
"""
import math

from PIL import Image, ImageDraw

import common as C
import engine as E
import theme as T

MODULE = "Module 02  ·  Definition and scope"


# ------------------------------------------------------------------ parts
def wheel_center():
    return 384, 566


def wheel_sectors(r=206, n=8):
    """Eight sector plates, one image each, so they can reveal in sequence."""
    cols = [T.TEAL, T.AMBER, T.LAVENDER, (96, 214, 200), (255, 140, 120),
            (150, 176, 255), (255, 205, 120), (110, 230, 176)]
    out = []
    for i in range(n):
        img = Image.new("RGBA", (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        a0 = -90 + i * (360 / n) + 2.0
        a1 = a0 + (360 / n) - 4.0
        d.pieslice((4, 4, r * 2 + 4, r * 2 + 4), a0, a1, fill=cols[i] + (150,))
        # thin highlight along the outer edge
        d.arc((4, 4, r * 2 + 4, r * 2 + 4), a0, a1, fill=(255, 255, 255, 150), width=2)
        out.append((img, a0))
    return out


def hub(r=88):
    img = Image.new("RGBA", (r * 2, r * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((0, 0, r * 2 - 1, r * 2 - 1), fill=(10, 18, 42, 245),
              outline=T.TEAL + (200,), width=2)
    t = E.text_layer(["WHOLE", "PERSON"], T.F(23, "black"), T.IVORY, tracking=2.0,
                     leading=1.05)
    img.alpha_composite(t, ((img.width - t.width) // 2, (img.height - t.height) // 2))
    return img


# ------------------------------------------------------------------ build
def build(duration):
    tracks = []
    cx, cy = wheel_center()

    # ---------------- persistent header -------------------------------
    tracks.append(E.Track(C.kicker("A WORKING DEFINITION", T.AMBER), 124, 158,
                          t0=0.6, dur=0.55, dy=18, t_out=86.0, out_dy=-14, out_dur=0.45))
    tracks.append(E.Track(C.heading("WHAT IT IS  —  AND IS NOT", 46),
                          124, 200, t0=0.75, dur=0.7, dy=26,
                          clip=(110, 184, 1400, 258)))

    # ---------------- beat A: definition ------------------------------
    definition = ("Mental health counseling is a professional relationship in which a "
                  "trained counsellor helps a person to understand, work through, and "
                  "live better with emotional, psychological, and relational "
                  "difficulties, in order to move toward greater wellbeing, healthier "
                  "functioning, and a more meaningful life.")
    d0 = T.F(38, "regular")
    block = E.text_layer([" "], d0, T.IVORY)
    probe = ImageDraw.Draw(Image.new("L", (8, 8)))
    lines = T.wrap(probe, definition, d0, 1000)
    block = E.text_layer(lines, d0, T.IVORY, leading=1.42, pad=10)
    tracks.append(E.Track(block, 124, 296, t0=2.4, dur=0.7, dy=26,
                          t_out=86.0, out_dy=-24, out_dur=0.5))

    # the two "nots"
    for i, (txt, t0) in enumerate([
            ("NOT a mechanic who removes a defective part", 34.0),
            ("NOT a dispenser of advice", 40.0)]):
        y = 700 + i * 74
        f = T.F(31, "semibold")
        lab = E.text_layer([txt], f, (222, 214, 226), tracking=0.4)
        tracks.append(E.Track(lab, 124, y, t0=t0, dur=0.6, dy=20,
                              t_out=86.0, out_dy=-20, out_dur=0.45))
        strike = Image.new("RGBA", (lab.width + 16, 3), T.CORAL + (235,))
        tracks.append(E.Track(
            strike, 120, y + 22, t0=t0 + 0.35, dur=0.45, ease="outcubic", fade="none",
            t_out=86.0, out_dy=-20, out_dur=0.45,
            clip=lambda t, y=y, t0=t0, w=lab.width + 16: (
                120, y + 14, 120 + w * E.ease_out_cubic(E.clamp((t - t0 - 0.35) / 0.45)),
                y + 32)))

    # Ada case card
    cw, ch = 616, 486
    ada = C.card(cw, ch, T.TEAL)
    d = ImageDraw.Draw(ada)
    T.draw_text(d, (30, 26), "THE CASE  ·  ADA, 34", T.F(22, "display2"), T.TEAL, tracking=3.2)
    T.draw_text(d, (30, 66), "Secondary school teacher", T.F(30, "black"), T.IVORY)
    T.draw_text(d, (30, 108), "Married  ·  one son, aged seven", T.F(21, "regular"),
                (176, 192, 220))
    d.rectangle((30, 150, cw - 30, 152), fill=(90, 130, 190, 90))
    facts = ["Eight months of broken sleep on Sunday nights",
             "Chest tightens around 8 p.m.",
             "Snappy on Monday, guilty by Monday night",
             "Tried yoga, melatonin and willpower",
             "Nothing addressed what was actually happening"]
    tracks.append(E.Track(ada, 1180, 250, t0=56.0, dur=0.75, dy=34, ease="outquart",
                          t_out=88.0, out_dy=-26, out_dur=0.5))
    for i, fct in enumerate(facts):
        row = E.text_layer(["—  " + fct], T.F(21, "medium"), (206, 219, 240), tracking=0.3)
        tracks.append(E.Track(row, 1212, 436 + i * 62, t0=58.0 + i * 3.2, dur=0.5, dy=16,
                              t_out=88.0, out_dy=-18, out_dur=0.45))

    # ---------------- beat B: the wheel + what it is -------------------
    sectors = wheel_sectors()
    for i, (img, a0) in enumerate(sectors):
        rad = math.radians(a0 + 22.5)
        dx, dy = math.cos(rad) * 34, math.sin(rad) * 34
        tracks.append(E.Track(img, cx - 210, cy - 210, t0=92.0 + i * 0.28, dur=0.62,
                              dx=dx, dy=dy, ease="outquart",
                              t_out=172.0 + i * 0.06, out_dy=-20, out_dur=0.4))
    tracks.append(E.Track(hub(), cx - 88, cy - 88, t0=94.6, dur=0.5, dy=18,
                          t_out=172.6, out_dy=-18, out_dur=0.4))

    legend = ["Emotional", "Physical", "Occupational", "Intellectual",
              "Social", "Meaning and purpose", "Environmental", "Financial"]
    cols = [T.TEAL, T.AMBER, T.LAVENDER, (96, 214, 200), (255, 140, 120),
            (150, 176, 255), (255, 205, 120), (110, 230, 176)]
    for i, (lab, col) in enumerate(zip(legend, cols)):
        li = E.text_layer(["•  " + lab], T.F(19, "medium"), (196, 210, 236), tracking=0.2)
        gx = 132 + (i % 2) * 290
        gy = 812 + (i // 2) * 34
        dot = Image.new("RGBA", (10, 10), col + (255,))
        tracks.append(E.Track(dot, gx, gy + 8, t0=97.0 + i * 0.12, dur=0.35,
                              t_out=172.0, out_dy=-14, out_dur=0.35))
        tracks.append(E.Track(li, gx + 20, gy, t0=97.0 + i * 0.12, dur=0.45, dy=12,
                              t_out=172.0, out_dy=-14, out_dur=0.35))

    attrs = [("RELATIONAL", "It works through the bond — the bond is the instrument, not the courtesy", T.TEAL),
             ("GOAL-ORIENTED", "Together, counsellor and client define what better would look like", T.AMBER),
             ("STRUCTURED", "A process with a beginning, a middle and an end", T.LAVENDER),
             ("ETHICAL AND BOUNDED", "Informed consent, confidentiality, clear limits", T.TEAL),
             ("DEVELOPMENTAL", "Builds strength and prevents distress, not only relief", T.AMBER),
             ("EVIDENCE-INFORMED", "Research and supervised practice, not preference alone", T.LAVENDER)]
    for i, (head, body, col) in enumerate(attrs):
        y = 264 + i * 100
        box = C.card(940, 84, col)
        d = ImageDraw.Draw(box)
        T.draw_text(d, (26, 14), head, T.F(22, "display2"), col, tracking=2.6)
        T.draw_text(d, (26, 48), body, T.F(21, "regular"), (200, 214, 238), tracking=0.2)
        tracks.append(E.Track(box, 792, y, t0=96.0 + i * 1.5, dur=0.6, dy=26,
                              t_out=174.0 + i * 0.05, out_dy=-18, out_dur=0.4))

    # ---------------- beat C: is / is not ------------------------------
    is_items = ["A professional relationship with one focus: the client",
                "Structured across a process with clear stages",
                "Evidence-informed, and revised by supervision",
                "Ethical, bounded and honestly documented",
                "A place where a person can finally hear themselves"]
    not_items = ["Friendship, however warm it feels",
                 "The giving of advice, however sensible",
                 "A séance with a past that cannot be changed",
                 "The counsellor's opinions as the agenda",
                 "Interchangeable with other helping professions"]
    for col_i, (title, items, colour, accent) in enumerate([
            ("IT IS", is_items, T.TEAL, T.TEAL), ("IT IS NOT", not_items, T.CORAL, T.CORAL)]):
        x = 124 + col_i * 852
        w, h = 796, 604
        panel = C.card(w, h, accent, fill=(13, 24, 52, 214))
        d = ImageDraw.Draw(panel)
        T.draw_text(d, (34, 26), title, T.F(34, "black"), accent, tracking=4.0)
        d.rectangle((34, 84, w - 34, 86), fill=colour + (120,))
        tracks.append(E.Track(panel, x, 268, t0=178.0 + col_i * 0.35, dur=0.7, dy=40,
                              t_out=256.0 + col_i * 0.1, out_dy=-24, out_dur=0.5))
        for i, it in enumerate(items):
            icon = "✓" if col_i == 0 else "✕"
            row = E.text_layer([f"{icon}   {it}"], T.F(23, "medium"),
                               (210, 224, 244) if col_i == 0 else (226, 200, 202), tracking=0.2)
            tracks.append(E.Track(row, x + 36, 396 + i * 92, t0=180.0 + 8.0 * i + col_i * 0.4,
                                  dur=0.5, dy=18, t_out=256.0, out_dy=-18, out_dur=0.45))

    # ---------------- beat D: the professions --------------------------
    profs = [("PSYCHIATRIST", "Medical doctor; can prescribe\nmedication", (255, 140, 120)),
             ("CLINICAL\nPSYCHOLOGIST", "Doctoral training in\nassessment and therapy", T.LAVENDER),
             ("MENTAL HEALTH\nCOUNSELLOR", "Growth, wellness and\nrelationships — this is us", T.TEAL),
             ("SOCIAL WORKER", "Social systems, community,\ncase management", T.AMBER),
             ("COACH", "Strategy and performance;\nnot clinical treatment", (150, 176, 255))]
    tw = 318
    for i, (name, body, col) in enumerate(profs):
        x = 124 + i * (tw + 16)
        h = 300 if i != 2 else 300
        box = C.card(tw, h, col, fill=(13, 24, 52, 226) if i == 2 else (12, 22, 48, 196))
        d = ImageDraw.Draw(box)
        yy = 30
        for j, ln in enumerate(name.split("\n")):
            T.draw_text(d, (24, yy + j * 30), ln, T.F(23, "black"),
                        col if i == 2 else T.IVORY, tracking=1.2)
        T.paragraph(box, (24, 120), body, T.F(19, "regular"), (186, 202, 228), tw - 48,
                    leading=1.35)
        tracks.append(E.Track(box, x, 268, t0=258.0 + i * 0.5, dur=0.66, dy=34,
                              t_out=352.0 + i * 0.06, out_dy=-22, out_dur=0.45))
        if i == 2:
            tag = E.text_layer(["OUR ROLE"], T.F(17, "semibold"), T.INDIGO, tracking=2.6)
            pad = 10
            pill = Image.new("RGBA", (tag.width + pad * 2, 30), T.TEAL + (255,))
            pill.alpha_composite(tag, (pad, 5))
            tracks.append(E.Track(pill, x + 20, 508, t0=262.0, dur=0.45, dy=12,
                                  t_out=352.0, out_dy=-14, out_dur=0.4))

    scope = E.text_layer(["Know which hat you are wearing — and refer without shame."],
                         T.F(30, "semibold"), T.IVORY, tracking=0.4)
    tracks.append(E.Track(scope, 124, 640, t0=266.0, dur=0.7, dy=22,
                          t_out=354.0, out_dy=-18, out_dur=0.45))
    C.draw_rule(tracks, 124, 618, 520, T.AMBER, t0=265.0, dur=0.6)

    C.furniture(tracks, "02", MODULE, duration)
    return C.plate_bg(duration), tracks
