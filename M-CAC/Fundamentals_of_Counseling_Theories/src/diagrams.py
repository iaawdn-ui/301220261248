"""Animated concept diagrams. Every animation uses translation, opacity, and stroke draw-on only.
NO zoom / NO scale transforms anywhere.
"""
import math
from PIL import ImageFont

W, H = 1920, 1080
NAVY   = (15, 37, 68)
NAVY2  = (24, 57, 96)
TEAL   = (14, 138, 138)
TEAL_L = (222, 243, 242)
AMBER  = (242, 169, 59)
AMBER_L= (254, 244, 224)
CORAL  = (232, 111, 81)
CORAL_L= (253, 235, 229)
INK    = (26, 42, 62)
MUTED  = (92, 110, 132)
WHITE  = (255, 255, 255)
CLOUD  = (247, 249, 252)
LINE   = (210, 222, 234)

def font(size, bold=False, serif=False):
    base = "/usr/share/fonts/truetype/dejavu/"
    name = ("DejaVuSerif-Bold.ttf" if serif else
            ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"))
    return ImageFont.truetype(base + name, size)

def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))

def ease(v):
    v = clamp(v)
    return 1 - (1 - v) ** 3

def step(p, start, dur=0.22):
    return ease((p - start) / dur)

def rgba(c, a):
    return (c[0], c[1], c[2], int(clamp(a) * 255))

def wrapped(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def box(draw, x, y, w, h, a, fill=WHITE, outline=LINE, radius=18, border=2, accent=None):
    if a <= 0: return
    draw.rounded_rectangle((x, y, x+w, y+h), radius=radius,
                           fill=rgba(fill, a), outline=rgba(outline, a), width=border)
    if accent:
        draw.rounded_rectangle((x, y, x+8, y+h), radius=4, fill=rgba(accent, a))

def centered(draw, lines, cx, y, f, color, a, lh=None):
    lh = lh or int(f.size * 1.32)
    for i, ln in enumerate(lines):
        tw = draw.textlength(ln, font=f)
        draw.text((cx - tw/2, y + i*lh), ln, font=f, fill=rgba(color, a))

def node(draw, x, y, w, h, title, sub, a, fill=WHITE, accent=TEAL, tsize=25, ssize=19):
    if a <= 0: return
    box(draw, x, y, w, h, a, fill=fill, outline=LINE, accent=accent, radius=14)
    lines = wrapped(draw, title, font(tsize, True), w - 40)
    ty = y + (h - (len(lines)*int(tsize*1.25) + (26 if sub else 0))) / 2
    for i, ln in enumerate(lines):
        draw.text((x+26, ty + i*int(tsize*1.25)), ln, font=font(tsize, True), fill=rgba(INK, a))
    if sub:
        sy = ty + len(lines)*int(tsize*1.25) + 8
        draw.text((x+26, sy), sub, font=font(ssize), fill=rgba(MUTED, a))

def arrow(draw, x1, y1, x2, y2, a, color=TEAL, width=5, progress=1.0):
    """Stroke draw-on: only the line length grows; no scaling of objects."""
    if a <= 0 or progress <= 0: return
    ex = x1 + (x2 - x1) * clamp(progress)
    ey = y1 + (y2 - y1) * clamp(progress)
    draw.line((x1, y1, ex, ey), fill=rgba(color, a), width=width)
    if progress >= 0.98:
        ang = math.atan2(y2-y1, x2-x1)
        L = 15
        for s in (-1, 1):
            px = ex - L * math.cos(ang + s*0.55)
            py = ey - L * math.sin(ang + s*0.55)
            draw.line((ex, ey, px, py), fill=rgba(color, a), width=width)

def label(draw, text, x, y, a, size=22, color=MUTED, bold=False, maxw=None):
    if a <= 0: return
    f = font(size, bold)
    for i, ln in enumerate(wrapped(draw, text, f, maxw or 1600)):
        draw.text((x, y + i*int(size*1.35)), ln, font=f, fill=rgba(color, a))

# ---------------------------------------------------------------- DIAGRAMS
def d_hierarchy(d, p):
    items = [("THEORY", "The big explanation of how change happens", NAVY, WHITE),
             ("APPROACH", "The wider relationship style and goals", TEAL, WHITE),
             ("TECHNIQUE", "One practical tool: a question, chart, or exercise", AMBER, INK)]
    for i, (t, s, bg, fg) in enumerate(items):
        a = step(p, 0.05 + i*0.22)
        dy = int((1-a) * 26)
        x, y, w, h = 430, 315 + i*180 + dy, 1060, 132
        d.rounded_rectangle((x, y, x+w, y+h), radius=18, fill=rgba(bg, a))
        d.text((x+42, y+24), t, font=font(32, True), fill=rgba(fg, a))
        d.text((x+42, y+72), s, font=font(23), fill=rgba(fg, a*0.92))
        if i < 2:
            arrow(d, 960, y+h+6, 960, y+h+36, step(p, 0.20+i*0.22), MUTED, 4, step(p, 0.20+i*0.22))

def d_lineages(d, p):
    items = [("PSYCHODYNAMIC", "Inner conflict & early bonds", NAVY),
             ("BEHAVIORAL", "Learning & consequences", TEAL),
             ("COGNITIVE", "Thoughts shape feelings", AMBER),
             ("HUMANISTIC", "Growth, empathy & meaning", CORAL),
             ("DEVELOPMENTAL", "Age & ecological systems", NAVY2),
             ("FAMILY SYSTEMS", "Relationships as a network", TEAL),
             ("BRIEF & NARRATIVE", "Solutions, stories & strengths", AMBER),
             ("TRAUMA-INFORMED", "Safety, choice & regulation", CORAL)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.03 + i*0.09)
        dx = int((1-a) * 24)
        col, row = i % 4, i // 4
        x, y = 140 + col*420 + dx, 340 + row*230
        box(d, x, y, 380, 185, a, fill=WHITE, accent=c)
        d.text((x+28, y+30), t, font=font(22, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, s, font(21), 325)):
            d.text((x+28, y+82+j*30), ln, font=font(21), fill=rgba(INK, a))
    label(d, "Each lineage is a lamp on a different part of the same room.", 140, 840, step(p, 0.75), 24, MUTED, True)

def d_timeline_early(d, p):
    items = [("1890s", "Freud", "Inner conflict, unconscious"),
             ("1900s", "Pavlov", "Classical conditioning"),
             ("1910s", "Watson", "Observable behaviour"),
             ("1930s", "Rogers", "Person-centred empathy"),
             ("1930s", "Piaget", "Stages of children's thinking"),
             ("1940s", "Erikson", "Lifespan psychosocial stages"),
             ("1950s", "Bateson", "Families as living systems")]
    x0, x1, y = 170, 1750, 620
    arrow(d, x0, y, x1, y, step(p, 0.02), NAVY2, 6, step(p, 0.02))
    for i, (yr, who, what) in enumerate(items):
        a = step(p, 0.08 + i*0.10)
        x = x0 + int((x1-x0) * i / (len(items)-1))
        up = (i % 2 == 0)
        d.ellipse((x-11, y-11, x+11, y+11), fill=rgba(TEAL if up else AMBER, a))
        by = y - 235 if up else y + 45
        box(d, x-112, by, 224, 170, a, fill=WHITE, accent=TEAL if up else AMBER)
        d.text((x-92, by+18), yr, font=font(19, True), fill=rgba(MUTED, a))
        d.text((x-92, by+52), who, font=font(25, True), fill=rgba(INK, a))
        for j, ln in enumerate(wrapped(d, what, font(18), 184)):
            d.text((x-92, by+94+j*24), ln, font=font(18), fill=rgba(MUTED, a))

def d_timeline_late(d, p):
    items = [("1950s", "Skinner", "Operant conditioning"),
             ("1960s", "Bowlby & Ainsworth", "Attachment & secure base"),
             ("1960s", "Ellis & Beck", "Cognitive therapy / REBT"),
             ("1960s", "Axline", "Non-directive play therapy"),
             ("1970s", "Bowen & Minuchin", "Family systems & structure"),
             ("1980s", "de Shazer & Berg", "Solution-focused brief therapy"),
             ("1990s", "White & Epston", "Narrative therapy"),
             ("2000s+", "Trauma-informed", "Safety, regulation, evidence")]
    x0, x1, y = 150, 1770, 600
    arrow(d, x0, y, x1, y, step(p, 0.02), NAVY2, 6, step(p, 0.02))
    for i, (yr, who, what) in enumerate(items):
        a = step(p, 0.06 + i*0.09)
        x = x0 + int((x1-x0) * i / (len(items)-1))
        up = (i % 2 == 0)
        d.ellipse((x-10, y-10, x+10, y+10), fill=rgba(TEAL if up else CORAL, a))
        by = y - 225 if up else y + 40
        box(d, x-100, by, 200, 165, a, fill=WHITE, accent=TEAL if up else CORAL)
        d.text((x-82, by+14), yr, font=font(18, True), fill=rgba(MUTED, a))
        d.text((x-82, by+44), who, font=font(20, True), fill=rgba(INK, a))
        for j, ln in enumerate(wrapped(d, what, font(16), 165)):
            d.text((x-82, by+84+j*22), ln, font=font(16), fill=rgba(MUTED, a))

def d_iceberg(d, p):
    # Water surface
    a0 = step(p, 0.02)
    d.rectangle((150, 440, 1770, 860), fill=rgba((218, 238, 246), a0))
    d.line((150, 440, 1770, 440), fill=rgba(TEAL, a0), width=6)
    label(d, "Waterline — conscious awareness", 160, 404, a0, 20, TEAL, True)
    # Iceberg polygon (fixed geometry, revealed by opacity — no zoom)
    a1 = step(p, 0.12)
    d.polygon([(820, 440), (910, 310), (980, 250), (1050, 310), (1140, 440),
               (1380, 690), (1260, 820), (700, 820), (580, 680)],
              fill=rgba((206, 231, 243), a1), outline=rgba((92, 155, 185), min(1.0, a1*1.0)), width=5)
    layers = [(260, 430, "CONSCIOUS", "What I know I am thinking and feeling now", NAVY, (232, 239, 248)),
              (470, 620, "PRECONSCIOUS", "Memories I can recall with a little effort", TEAL, TEAL_L),
              (655, 820, "UNCONSCIOUS", "Hidden feelings, wishes & early memories", CORAL, CORAL_L)]
    for i, (y0, y1, t, s, c, bgc) in enumerate(layers):
        a = step(p, 0.22 + i*0.22)
        d.rectangle((1480, y0, 1800, y1), fill=rgba(bgc, a), outline=rgba(c, a), width=3)
        d.text((1500, y0+18), t, font=font(21, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, s, font(17), 285)):
            d.text((1500, y0+56+j*24), ln, font=font(17), fill=rgba(INK, a))
    label(d, "Example: snapping in traffic while the real anger began earlier at work.", 160, 872, step(p, 0.80), 22, MUTED, True)

def d_erikson(d, p):
    items = [("INFANCY", "Trust vs. Mistrust", "Can I count on my caregivers?"),
             ("EARLY CHILDHOOD", "Autonomy vs. Shame", "Can I do things for myself?"),
             ("PRESCHOOL", "Initiative vs. Guilt", "May I explore and imagine?"),
             ("SCHOOL AGE", "Industry vs. Inferiority", "Can I learn and feel competent?"),
             ("ADOLESCENCE", "Identity vs. Confusion", "Who am I becoming?")]
    for i, (age, conflict, q) in enumerate(items):
        a = step(p, 0.04 + i*0.15)
        dy = int((1-a)*24)
        x, y = 170, 315 + i*122 + dy
        c = CORAL if i == 4 else (TEAL if i % 2 == 0 else NAVY2)
        box(d, x, y, 1580, 100, a, fill=WHITE, accent=c)
        d.text((x+34, y+20), age, font=font(19, True), fill=rgba(c, a))
        d.text((x+34, y+52), conflict, font=font(25, True), fill=rgba(INK, a))
        d.text((x+560, y+36), q, font=font(23), fill=rgba(MUTED, a))

def d_attachment(d, p):
    a1 = step(p, 0.04)
    node(d, 160, 360, 400, 150, "Responsive Caregiver", "Warm · Predictable · Attuned", a1, TEAL_L, TEAL)
    arrow(d, 570, 435, 720, 435, step(p, 0.20), TEAL, 5, step(p, 0.20))
    node(d, 730, 360, 400, 150, "Secure Base", "'Someone reliable is behind me'", step(p, 0.26), WHITE, NAVY)
    arrow(d, 1140, 435, 1290, 435, step(p, 0.42), TEAL, 5, step(p, 0.42))
    node(d, 1300, 360, 440, 150, "Confident Exploration", "Play · Learn · Return for comfort", step(p, 0.48), AMBER_L, AMBER)
    patterns = [("SECURE", "Distressed on leave, comforted on return", TEAL),
                ("AVOIDANT", "Turns away, hides distress", NAVY2),
                ("AMBIVALENT", "Clings, hard to soothe", AMBER),
                ("DISORGANISED", "Frozen, contradictory behaviour", CORAL)]
    label(d, "Ainsworth's Patterns", 160, 575, step(p, 0.60), 24, NAVY, True)
    for i, (t, s, c) in enumerate(patterns):
        a = step(p, 0.64 + i*0.08)
        x = 160 + i*410
        box(d, x, 625, 380, 155, a, fill=WHITE, accent=c)
        d.text((x+26, 650), t, font=font(22, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, s, font(19), 325)):
            d.text((x+26, 693+j*26), ln, font=font(19), fill=rgba(INK, a))
    label(d, "Patterns are powerful starting points — not destiny.", 160, 860, step(p, 0.92), 22, MUTED, True)

def d_classical(d, p):
    a1, a2, a3 = step(p, 0.05), step(p, 0.30), step(p, 0.55)
    node(d, 130, 380, 420, 160, "Bell (neutral signal)", "Before conditioning: no fear", a1, WHITE, MUTED)
    arrow(d, 560, 460, 700, 460, step(p, 0.22), TEAL, 5, step(p, 0.22))
    node(d, 710, 380, 460, 160, "Repeated pairing", "Bell + frightening assembly", a2, AMBER_L, AMBER)
    arrow(d, 1180, 460, 1320, 460, step(p, 0.48), TEAL, 5, step(p, 0.48))
    node(d, 1330, 380, 460, 160, "Bell alone → Fear", "Stomach tightens on hearing it", a3, CORAL_L, CORAL)
    label(d, "Classical conditioning: a neutral cue acquires emotional meaning through association.",
          130, 650, step(p, 0.78), 24, MUTED, True)
    label(d, "Clinical implication: rebuild safety through new, calm, repeated experiences.",
          130, 710, step(p, 0.86), 24, TEAL, True)

def d_reinforcement(d, p):
    quads = [(180, 330, "POSITIVE REINFORCEMENT", "Add something wanted → behaviour grows", "Praise, sticker, warm attention", TEAL),
             (990, 330, "NEGATIVE REINFORCEMENT", "Remove something unpleasant → behaviour grows", "Alarm stops when you get up", NAVY2),
             (180, 620, "PUNISHMENT", "Add unpleasant / remove wanted → behaviour reduces", "Loss of privilege, time-out", CORAL),
             (990, 620, "EXTINCTION", "Stop the reward → behaviour gradually fades", "No attention for bedtime calls", AMBER)]
    for i, (x, y, t, s, ex, c) in enumerate(quads):
        a = step(p, 0.05 + i*0.16)
        box(d, x, y, 750, 240, a, fill=WHITE, accent=c)
        d.text((x+34, y+28), t, font=font(24, True), fill=rgba(c, a))
        d.text((x+34, y+82), s, font=font(21, True), fill=rgba(INK, a))
        d.text((x+34, y+140), "Example: " + ex, font=font(20), fill=rgba(MUTED, a))

def d_modelling(d, p):
    items = [("OBSERVE", "Watch a real person (or video)", NAVY),
             ("MODEL", "Copy the behaviour & emotional tone", TEAL),
             ("SELF-EFFICACY", "'I can do this' grows through small wins", AMBER)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.05 + i*0.22)
        x = 150 + i*570
        node(d, x, 370, 470, 200, t, s, a, WHITE, c, 28, 20)
        if i < 2:
            arrow(d, x+480, 470, x+560, 470, step(p, 0.20+i*0.22), TEAL, 5, step(p, 0.20+i*0.22))
    label(d, "Bandura: children learn what they see — and what gets rewarded.",
          150, 690, step(p, 0.78), 25, MUTED, True)
    label(d, "Praise effort ('You kept trying'), not only talent ('You are clever').",
          150, 750, step(p, 0.86), 24, TEAL, True)

def d_cbt_triangle(d, p):
    pts = [(960, 330), (520, 760), (1400, 760)]
    names = ["THOUGHT", "FEELING", "BEHAVIOUR"]
    subs = ["'Nobody likes me'", "Shame & sadness", "Withdraw / snap"]
    cols = [NAVY, CORAL, TEAL]
    for i, ((x, y), t, s, c) in enumerate(zip(pts, names, subs, cols)):
        a = step(p, 0.04 + i*0.16)
        dy = int((1-a)*22)
        cx, cy = x, y+dy
        d.rounded_rectangle((cx-205, cy-78, cx+205, cy+78), radius=18,
                            fill=rgba(WHITE, a), outline=rgba(c, a), width=4)
        d.text((cx-175, cy-48), t, font=font(26, True), fill=rgba(c, a))
        d.text((cx-175, cy-6), s, font=font(20), fill=rgba(INK, a))
    edges = [(0,1,0.35), (1,2,0.52), (2,0,0.69)]
    for i, j, st in edges:
        x1,y1 = pts[i]; x2,y2 = pts[j]
        pr = step(p, st)
        # shorten line to box edges
        dx,dy = x2-x1, y2-y1
        L = math.hypot(dx,dy); ux,uy = dx/L, dy/L
        arrow(d, x1+ux*205, y1+uy*80, x2-ux*205, y2-uy*80, step(p, st), MUTED, 4, pr)
    label(d, "Event: no reply for two hours  →  Meaning  →  Response",
          150, 900, step(p, 0.85), 23, MUTED, True)

def d_cbt_steps(d, p):
    items = [("1", "Situation", "What happened?"),
             ("2", "Emotion", "What did I feel?"),
             ("3", "Automatic thought", "What went through my mind?"),
             ("4", "Evidence", "For and against — like a fair lawyer"),
             ("5", "Balanced thought", "A fairer, more useful view")]
    for i, (n, t, s) in enumerate(items):
        a = step(p, 0.04 + i*0.15)
        x = 140 + i*335
        box(d, x, 380, 305, 235, a, fill=WHITE, accent=TEAL if i<4 else AMBER)
        d.ellipse((x+22, 405, x+72, 455), fill=rgba(NAVY, a))
        centered(d, [n], x+47, 412, font(26, True), WHITE, a)
        d.text((x+24, 478), t, font=font(22, True), fill=rgba(INK, a))
        for j, ln in enumerate(wrapped(d, s, font(18), 260)):
            d.text((x+24, 525+j*26), ln, font=font(18), fill=rgba(MUTED, a))
        if i < 4:
            arrow(d, x+310, 495, x+330, 495, step(p, 0.14+i*0.15), TEAL, 4, step(p, 0.14+i*0.15))

def d_piaget(d, p):
    items = [("0–2 yrs", "Sensorimotor", "Senses & movement"),
             ("2–7 yrs", "Preoperational", "Symbols, egocentric, magical thinking"),
             ("7–11 yrs", "Concrete operational", "Logic about concrete things & rules"),
             ("11–12+ yrs", "Formal operational", "Abstract & hypothetical reasoning")]
    for i, (age, t, s) in enumerate(items):
        a = step(p, 0.05 + i*0.18)
        x, y = 180 + i*400, 720 - i*105
        box(d, x, y, 355, 175, a, fill=WHITE, accent=[TEAL, AMBER, CORAL, NAVY][i])
        d.text((x+24, y+22), age, font=font(20, True), fill=rgba(MUTED, a))
        d.text((x+24, y+58), t, font=font(22, True), fill=rgba(INK, a))
        for j, ln in enumerate(wrapped(d, s, font(18), 305)):
            d.text((x+24, y+102+j*24), ln, font=font(18), fill=rgba(MUTED, a))
    label(d, "Fit the method to the stage: no evidence lists for a five-year-old.",
          180, 860, step(p, 0.85), 23, MUTED, True)

def d_abcde(d, p):
    items = [("A", "Activating event", "A friend cancels plans"),
             ("B", "Belief", "'He must never cancel — unbearable!'"),
             ("C", "Consequence", "Fury, closes the friendship"),
             ("D", "Dispute", "Is that a law of the universe?"),
             ("E", "New Effect", "'Disappointed, but I can handle it'")]
    for i, (L, t, s) in enumerate(items):
        a = step(p, 0.04 + i*0.16)
        x = 130 + i*340
        box(d, x, 380, 310, 245, a, fill=WHITE, accent=TEAL if i<3 else AMBER)
        d.text((x+26, 405), L, font=font(46, True), fill=rgba(NAVY if i<3 else AMBER, a))
        d.text((x+26, 480), t, font=font(22, True), fill=rgba(INK, a))
        for j, ln in enumerate(wrapped(d, s, font(19), 260)):
            d.text((x+26, 525+j*28), ln, font=font(19), fill=rgba(MUTED, a))
        if i < 4:
            arrow(d, x+315, 500, x+335, 500, step(p, 0.14+i*0.16), TEAL, 4, step(p, 0.14+i*0.16))

def d_rogers(d, p):
    items = [("CONGRUENCE", "Genuineness", "Real and honest, not a mask", NAVY),
             ("UNCONDITIONAL\nPOSITIVE REGARD", "Acceptance", "Value the person, not every act", TEAL),
             ("ACCURATE EMPATHY", "Understanding", "'Did I get that right?'", AMBER)]
    for i, (t, s, ex, c) in enumerate(items):
        a = step(p, 0.06 + i*0.20)
        dy = int((1-a)*26)
        x = 180 + i*540
        d.rounded_rectangle((x, 330+dy, x+470, 760+dy), radius=20,
                            fill=rgba(WHITE, a), outline=rgba(c, a), width=4)
        d.rectangle((x, 330+dy, x+470, 400+dy), fill=rgba(c, a))
        lc = WHITE if c != AMBER else INK
        for j, ln in enumerate(t.split("\n")):
            d.text((x+28, 345+dy+j*30), ln, font=font(23, True), fill=rgba(lc, a))
        d.text((x+28, 450+dy), s, font=font(30, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, ex, font(22), 410)):
            d.text((x+28, 520+dy+j*32), ln, font=font(22), fill=rgba(INK, a))
    label(d, "The counselor clears the path; the young person discovers their own next step.",
          180, 860, step(p, 0.78), 23, MUTED, True)

def d_maslow(d, p):
    items = [("SELF-ACTUALISATION", "Becoming one's fullest self", CORAL),
             ("ESTEEM", "Competence & confidence", AMBER),
             ("BELONGING", "Connection & love", TEAL),
             ("SAFETY", "Predictability & protection", NAVY2),
             ("PHYSIOLOGICAL", "Food, sleep, shelter", NAVY)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.04 + (4-i)*0.14)
        w = 520 + i*260
        x = 960 - w/2
        y = 315 + i*112
        d.rounded_rectangle((x, y, x+w, y+96), radius=12,
                            fill=rgba(c, a))
        fg = INK if c == AMBER else WHITE
        d.text((x+28, y+18), t, font=font(22, True), fill=rgba(fg, a))
        d.text((x+28, y+56), s, font=font(19), fill=rgba(fg, a*0.92))
    label(d, "Meeting basic needs comes before demanding growth.", 160, 895, step(p, 0.80), 23, MUTED, True)

def d_playtherapy(d, p):
    items = [("FOLLOW THE LEAD", "The child chooses the play; the counselor joins respectfully", TEAL),
             ("REFLECT FEELINGS", "Name emotions gently: 'The baby is getting all the holding'", AMBER),
             ("HOLD WARM LIMITS", "'You may hit the clay; I will not let you hit me'", NAVY),
             ("WATCH THE STORY SHIFT", "Play often moves toward more flexible, hopeful scenes", CORAL)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.04 + i*0.18)
        x = 150 + (i % 2)*840
        y = 330 + (i // 2)*235
        box(d, x, y, 790, 195, a, fill=WHITE, accent=c)
        d.text((x+32, y+30), t, font=font(25, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, s, font(21), 720)):
            d.text((x+32, y+88+j*30), ln, font=font(21), fill=rgba(INK, a))

def d_kohlberg(d, p):
    items = [("CONSEQUENCES", "'Stealing is bad because you get punished'", NAVY),
             ("RULES & APPROVAL", "'It breaks the law; people would disapprove'", TEAL),
             ("SOCIAL CONTRACT", "'What does a fair society need?'", AMBER),
             ("UNIVERSAL PRINCIPLES", "Justice, respect, and human dignity", CORAL)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.05 + i*0.18)
        x, y = 170 + i*400, 720 - i*90
        box(d, x, y, 355, 185, a, fill=WHITE, accent=c)
        d.text((x+24, y+26), t, font=font(21, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, s, font(19), 305)):
            d.text((x+24, y+80+j*27), ln, font=font(19), fill=rgba(INK, a))
    label(d, "Moral reasoning is not the same as moral behaviour.", 170, 860, step(p, 0.80), 23, MUTED, True)

def d_vygotsky(d, p):
    a = step(p, 0.05)
    d.rounded_rectangle((180, 340, 1740, 790), radius=22, fill=rgba(WHITE, a), outline=rgba(LINE, a), width=3)
    d.rectangle((180, 340, 720, 790), fill=rgba((235, 241, 247), a))
    d.rectangle((720, 340, 1260, 790), fill=rgba(TEAL_L, a))
    d.rectangle((1260, 340, 1740, 790), fill=rgba(AMBER_L, a))
    label(d, "CAN DO ALONE", 220, 380, step(p, 0.14), 24, NAVY, True)
    label(d, "ZONE OF PROXIMAL DEVELOPMENT\n(with a helper's scaffold)", 760, 380,
          step(p, 0.32), 24, TEAL, True)
    label(d, "NOT YET", 1300, 380, step(p, 0.50), 24, AMBER, True)
    label(d, "Bicycle example: alone → wobbles; parent holds the seat → pedals 20 metres → rides independently.",
          220, 660, step(p, 0.68), 22, INK)
    label(d, "Co-regulate → child learns to calm themselves → gradually withdraw support.",
          220, 720, step(p, 0.80), 22, MUTED, True)

def d_ecological(d, p):
    cx, cy = 960, 600
    rings = [("CHRONOSYSTEM · change over time", 620, (247, 249, 252), MUTED),
             ("MACROSYSTEM · culture, laws, values", 510, (222, 243, 242), TEAL),
             ("EXOSYSTEM · work hours, housing, funding", 400, (254, 244, 224), AMBER),
             ("MESOSYSTEM · home ↔ school links", 290, (253, 235, 229), CORAL),
             ("MICROSYSTEM · family, school, peers", 180, (215, 232, 247), NAVY2)]
    for i, (t, r, bg, c) in enumerate(rings):
        a = step(p, 0.04 + i*0.14)
        d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=rgba(bg, a), outline=rgba(c, a), width=3)
        d.text((cx - d.textlength(t, font=font(18, True))/2, cy - r + 14), t,
               font=font(18, True), fill=rgba(c, a))
    a = step(p, 0.78)
    d.ellipse((cx-72, cy-72, cx+72, cy+72), fill=rgba(NAVY, a))
    centered(d, ["THE", "CHILD"], cx, cy-27, font(24, True), WHITE, a, 30)

def d_familyloop(d, p):
    items = [("Teen distress", "Panic / school refusal", CORAL),
             ("Parents step in", "Escort, stop arguing", AMBER),
             ("Overt conflict avoided", "Fragile peace holds", TEAL),
             ("System stabilises", "Symptom unintentionally maintained", NAVY)]
    pos = [(250, 350), (1120, 350), (1120, 650), (250, 650)]
    for i, ((t, s, c), (x, y)) in enumerate(zip(items, pos)):
        a = step(p, 0.04 + i*0.18)
        node(d, x, y, 530, 150, t, s, a, WHITE, c, 26, 19)
    edges = [(0,1,0.20), (1,2,0.42), (2,3,0.62), (3,0,0.80)]
    for i, j, st in edges:
        x1,y1 = pos[i]; x2,y2 = pos[j]
        pr = step(p, st)
        if i == 1: arrow(d, x1+265, y1+155, x2+265, y2-5, step(p, st), MUTED, 4, pr)
        elif i == 2: arrow(d, x1-5, y1+75, x2+535, y2+75, step(p, st), MUTED, 4, pr)
        elif i == 3: arrow(d, x1+265, y1-5, x2+265, y2+155, step(p, st), MUTED, 4, pr)
        else: arrow(d, x1+535, y1+75, x2-5, y2+75, step(p, st), MUTED, 4, pr)

def d_genogram(d, p):
    # Three generation genogram with lines drawn progressively
    nodes = [(420, 360, "Grandfather", "Silent after conflict", NAVY),
             (840, 360, "Grandmother", "Peacemaker", TEAL),
             (420, 620, "Father", "Travels often", NAVY2),
             (840, 620, "Mother", "Carries the worry", AMBER),
             (630, 840, "Amara, 13", "Stomach aches", CORAL),
             (980, 840, "Brother, 9", "Snapped at", TEAL)]
    edges = [(0,1,0.05), (0,2,0.18), (1,3,0.30), (2,3,0.42), (2,4,0.56), (3,4,0.66), (2,5,0.76), (3,5,0.84)]
    for i, j, st in edges:
        x1,y1,_,_,_ = nodes[i]; x2,y2,_,_,_ = nodes[j]
        arrow(d, x1+95, y1+45, x2+95, y2+45, step(p, st), LINE, 4, step(p, st))
    for i, (x, y, t, s, c) in enumerate(nodes):
        a = step(p, 0.04 + i*0.10)
        # male square / female circle is traditional genogram notation
        if t in ("Grandfather", "Father", "Brother, 9"):
            d.rectangle((x, y, x+190, y+90), fill=rgba(WHITE, a), outline=rgba(c, a), width=4)
        else:
            d.ellipse((x, y, x+190, y+90), fill=rgba(WHITE, a), outline=rgba(c, a), width=4)
        d.text((x+16, y+18), t, font=font(20, True), fill=rgba(INK, a))
        d.text((x+16, y+52), s, font=font(16), fill=rgba(MUTED, a))
    label(d, "Genogram: a visual map of relationship patterns across generations.", 1250, 430, step(p, 0.85), 23, MUTED, True, 580)
    label(d, "Triangulation: tension between two adults redirected toward a child.",
          1250, 540, step(p, 0.90), 22, TEAL, True, 580)

def d_boundaries(d, p):
    a = step(p, 0.04)
    d.rounded_rectangle((160, 320, 1760, 820), radius=22, fill=rgba(WHITE, a), outline=rgba(NAVY, a), width=4)
    d.text((190, 340), "FAMILY SYSTEM", font=font(24, True), fill=rgba(NAVY, a))
    # Parental subsystem
    a1 = step(p, 0.20)
    d.rounded_rectangle((230, 400, 900, 580), radius=16, fill=rgba(TEAL_L, a1), outline=rgba(TEAL, a1), width=3)
    d.text((260, 420), "PARENTAL SUBSYSTEM", font=font(21, True), fill=rgba(TEAL, a1))
    d.text((260, 470), "Shared adult responsibility", font=font(24, True), fill=rgba(INK, a1))
    d.text((260, 515), "Boundaries: clear but flexible", font=font(19), fill=rgba(MUTED, a1))
    # Sibling subsystem
    a2 = step(p, 0.42)
    d.rounded_rectangle((1000, 610, 1690, 770), radius=16, fill=rgba(AMBER_L, a2), outline=rgba(AMBER, a2), width=3)
    d.text((1030, 632), "SIBLING SUBSYSTEM", font=font(21, True), fill=rgba(AMBER, a2))
    d.text((1030, 682), "Play, argue, learn without adult roles", font=font(22, True), fill=rgba(INK, a2))
    label(d, "Parentified child: pulled into the parental subsystem too early.",
          230, 855, step(p, 0.70), 23, CORAL, True)

def d_scaling(d, p):
    a = step(p, 0.04)
    d.line((200, 620, 1720, 620), fill=rgba(NAVY2, a), width=6)
    for i in range(11):
        x = 200 + i*152
        av = step(p, 0.06 + i*0.035)
        d.line((x, 595, x, 645), fill=rgba(TEAL if i>0 else CORAL, av), width=4)
        centered(d, [str(i)], x, 660, font(24, True), INK, av)
    d.text((200, 400), "0 = Overwhelmed", font=font(25, True), fill=rgba(CORAL, step(p, 0.20)))
    d.text((1390, 400), "10 = Confident", font=font(25, True), fill=rgba(TEAL, step(p, 0.30)))
    a2 = step(p, 0.55)
    d.ellipse((200+3*152-18, 620-18, 200+3*152+18, 620+18), fill=rgba(AMBER, a2))
    label(d, "'Where are you today?' → 'What would move you up just ONE point?'",
          200, 760, step(p, 0.68), 26, NAVY, True)
    label(d, "Miracle question: 'Tomorrow morning, what is the first small sign things are different?'",
          200, 825, step(p, 0.80), 22, MUTED)

def d_externalise(d, p):
    a1 = step(p, 0.06)
    box(d, 160, 360, 700, 300, a1, fill=CORAL_L, accent=CORAL)
    d.text((200, 395), "PROBLEM-SATURATED STORY", font=font(22, True), fill=rgba(CORAL, a1))
    for j, ln in enumerate(["'I am a bad student.'", "'I am the aggressive one.'"]):
        d.text((200, 465+j*55), ln, font=font(30, True), fill=rgba(INK, a1))
    arrow(d, 880, 510, 1040, 510, step(p, 0.36), TEAL, 6, step(p, 0.36))
    a2 = step(p, 0.44)
    box(d, 1060, 360, 700, 300, a2, fill=TEAL_L, accent=TEAL)
    d.text((1100, 395), "EXTERNALISED STORY", font=font(22, True), fill=rgba(TEAL, a2))
    for j, ln in enumerate(["'The Worry Monster shows up'", "when I open my maths book.'"]):
        d.text((1100, 465+j*55), ln, font=font(28, True), fill=rgba(INK, a2))
    label(d, "The person is not the problem. The problem is the problem.",
          160, 780, step(p, 0.78), 27, NAVY, True)
    label(d, "Notice unique outcomes: times the young person resisted the story, however briefly.",
          160, 840, step(p, 0.86), 22, MUTED)

def d_modalities(d, p):
    items = [("PLAY", "Dolls, blocks, puppets — action as language", TEAL),
             ("ART", "Draw & tell the story — meaning belongs to the child", AMBER),
             ("SAND TRAY", "Miniatures arrange inner worlds safely", NAVY),
             ("MUSIC & MOVEMENT", "Rhythm and body for regulation & expression", CORAL),
             ("GESTALT", "Present-moment body awareness & sentence completion", TEAL),
             ("EXISTENTIAL", "Adolescent questions of freedom, meaning & responsibility", NAVY2)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.04 + i*0.12)
        x = 150 + (i % 3)*550
        y = 330 + (i // 3)*250
        box(d, x, y, 510, 205, a, fill=WHITE, accent=c)
        d.text((x+28, y+30), t, font=font(24, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, s, font(20), 450)):
            d.text((x+28, y+90+j*30), ln, font=font(20), fill=rgba(INK, a))

def d_trauma_principles(d, p):
    items = [("1 · SAFETY", NAVY), ("2 · TRUSTWORTHINESS", TEAL),
             ("3 · PEER SUPPORT", AMBER), ("4 · COLLABORATION", CORAL),
             ("5 · VOICE & CHOICE", TEAL), ("6 · CULTURAL HUMILITY", NAVY2)]
    for i, (t, c) in enumerate(items):
        a = step(p, 0.04 + i*0.12)
        x = 150 + (i % 3)*550
        y = 355 + (i // 3)*230
        box(d, x, y, 510, 180, a, fill=WHITE, accent=c)
        d.text((x+34, y+68), t, font=font(25, True), fill=rgba(c, a))
    label(d, "Shift the question: 'What happened to you, and what helps you feel safe now?'",
          150, 870, step(p, 0.80), 25, NAVY, True)

def d_trauma_flow(d, p):
    items = [("SAFETY", "Protect & make predictable", NAVY),
             ("REGULATION", "Calm the nervous system", TEAL),
             ("RELATIONSHIP", "Steady, attuned connection", AMBER),
             ("LEARNING", "Reflection & new skills", CORAL)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.04 + i*0.18)
        x = 130 + i*430
        node(d, x, 390, 370, 200, t, s, a, WHITE, c, 28, 20)
        if i < 3:
            arrow(d, x+380, 490, x+422, 490, step(p, 0.16+i*0.18), TEAL, 5, step(p, 0.16+i*0.18))
    label(d, "In a crisis: activate the safeguarding plan first. Theoretical elegance comes later.",
          130, 720, step(p, 0.80), 24, MUTED, True)

def d_common_factors(d, p):
    cx, cy = 960, 595
    a = step(p, 0.05)
    d.ellipse((cx-140, cy-95, cx+140, cy+95), fill=rgba(NAVY, a))
    centered(d, ["COMMON", "FACTORS"], cx, cy-32, font(28, True), WHITE, a, 38)
    items = [("THERAPEUTIC ALLIANCE", 150, 335), ("EMPATHY", 1180, 335),
             ("CLIENT HOPE", 150, 760), ("AGREED GOALS", 1180, 760)]
    for i, (t, x, y) in enumerate(items):
        av = step(p, 0.20 + i*0.15)
        box(d, x, y, 590, 120, av, fill=WHITE, accent=[TEAL, AMBER, CORAL, NAVY2][i])
        d.text((x+32, y+42), t, font=font(26, True), fill=rgba(INK, av))
        arrow(d, cx if x < 960 else cx, cy, x+295, y+60 if y < 500 else y+60,
              step(p, 0.35+i*0.15), LINE, 3, step(p, 0.35+i*0.15))

def d_decision_tree(d, p):
    items = [("1 · SAFETY", "Risk, hunger, crisis? → stabilise & refer", CORAL),
             ("2 · DEVELOPMENT", "Age, language, stage? → play vs. conversation", NAVY),
             ("3 · PATTERN", "Reward loop · thought · rupture · family?", TEAL),
             ("4 · GOALS", "What does the young person want?", AMBER),
             ("5 · REVIEW", "Explain, measure, revise if it does not help", NAVY2)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.04 + i*0.16)
        x = 150 + (i % 3)*560
        y = 330 + (i // 3)*265
        box(d, x, y, 520, 210, a, fill=WHITE, accent=c)
        d.text((x+28, y+30), t, font=font(24, True), fill=rgba(c, a))
        for j, ln in enumerate(wrapped(d, s, font(20), 460)):
            d.text((x+28, y+90+j*30), ln, font=font(20), fill=rgba(INK, a))
    label(d, "Integration without assessment is improvisation; integration with assessment is professional art.",
          150, 885, step(p, 0.86), 22, MUTED, True)

def d_confidentiality(d, p):
    a1 = step(p, 0.05)
    box(d, 150, 340, 780, 440, a1, fill=TEAL_L, accent=TEAL)
    d.text((190, 380), "PRIVATE BY DEFAULT", font=font(28, True), fill=rgba(TEAL, a1))
    for j, ln in enumerate(["A safe space to speak honestly.",
                            "Explain limits from session one,",
                            "in words the child understands.",
                            "Share general progress with caregivers,",
                            "not sensitive details that break trust."]):
        d.text((190, 450+j*52), ln, font=font(22), fill=rgba(INK, a1))
    a2 = step(p, 0.35)
    box(d, 990, 340, 780, 440, a2, fill=CORAL_L, accent=CORAL)
    d.text((1030, 380), "CLEAR, EXPLAINED LIMITS", font=font(28, True), fill=rgba(CORAL, a2))
    for j, ln in enumerate(["Risk of harm to self or others",
                            "Suspected abuse or neglect",
                            "What the law or a court requires",
                            "Guardian consent + child's assent",
                            "Supervision & accurate records"]):
        d.text((1030, 450+j*52), ln, font=font(22), fill=rgba(INK, a2))

def d_integrated_plan(d, p):
    items = [("SAFETY & RELATIONSHIP", "Trauma-informed, steady presence", NAVY),
             ("CAREGIVER & FAMILY WORK", "Attachment, boundaries, communication", TEAL),
             ("GENTLE CHILD TOOLS", "CBT, solution-focused, narrative", AMBER),
             ("MEASURE & REVIEW", "Simple agreed goals every few sessions", CORAL)]
    for i, (t, s, c) in enumerate(items):
        a = step(p, 0.05 + i*0.18)
        x = 150 + (i % 2)*850
        y = 330 + (i // 2)*245
        box(d, x, y, 770, 195, a, fill=WHITE, accent=c)
        d.text((x+30, y+32), t, font=font(25, True), fill=rgba(c, a))
        d.text((x+30, y+95), s, font=font(21), fill=rgba(INK, a))

DIAGRAMS = {
    "hierarchy": d_hierarchy, "lineages": d_lineages,
    "timeline_early": d_timeline_early, "timeline_late": d_timeline_late,
    "iceberg": d_iceberg, "erikson": d_erikson, "attachment": d_attachment,
    "classical": d_classical, "reinforcement": d_reinforcement, "modelling": d_modelling,
    "cbt_triangle": d_cbt_triangle, "cbt_steps": d_cbt_steps, "piaget": d_piaget,
    "abcde": d_abcde, "rogers": d_rogers, "maslow": d_maslow, "playtherapy": d_playtherapy,
    "kohlberg": d_kohlberg, "vygotsky": d_vygotsky, "ecological": d_ecological,
    "familyloop": d_familyloop, "genogram": d_genogram, "boundaries": d_boundaries,
    "scaling": d_scaling, "externalise": d_externalise, "modalities": d_modalities,
    "trauma_principles": d_trauma_principles, "trauma_flow": d_trauma_flow,
    "common_factors": d_common_factors, "decision_tree": d_decision_tree,
    "confidentiality": d_confidentiality, "integrated_plan": d_integrated_plan,
}
