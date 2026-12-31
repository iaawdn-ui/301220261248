"""
SCENE 05 — The helping process: five stages.  (~5:42)

A process path that draws itself left to right across five nodes. Each stage is
spotlighted as the narration reaches it and a detail plate explains the craft of
that stage. The final beat breaks the illusion of a straight line.
"""
from PIL import Image, ImageDraw, ImageFilter

import common as C
import engine as E
import theme as T

MODULE = "Module 05  ·  The helping process"

PATH_Y = 392
X0, X1 = 190, 1730

STAGES = [
    ("01", "ATTEND", "Build the relationship", T.TEAL, 8.0, 95.0,
     ["Welcome the person; explain confidentiality and its limits",
      "Gain informed consent; agree what will happen",
      "Notice how they are in the room, not only what they say",
      "Skip this and every technique sounds like an interrogation"]),
    ("02", "EXPLORE", "Gather and understand", T.LAVENDER, 95.0, 152.0,
     ["Story, history, context, risk, resources, and pattern",
      "Breadth before depth — the skill of this stage",
      "Ada arrives with sleep. By week two: her mother, the money, the culture",
      "This is map-making, not nosiness"]),
    ("03", "AGREE", "Set the goals", T.AMBER, 152.0, 198.0,
     ["Convert a vague wish into a workable goal, in the client's words",
      "\"I am stressed\" becomes a named plan with steps she wrote",
      "Name the difference between her goal, the family's, and yours",
      "A goal the client helped to write is a goal the client will keep"]),
    ("04", "ACT", "Work for change", T.TEAL, 198.0, 252.0,
     ["Now, and only now, you intervene directly",
      "Restructuring, behavioural experiment, exposure, regulation, narrative",
      "Skills offered in the first fifteen minutes are usually unhelpful",
      "The technique must arrive inside a relationship that can hold it"]),
    ("05", "END", "Consolidate", T.LAVENDER, 252.0, 292.0,
     ["Design the ending rather than let it happen",
      "Name what changed and the skills the client now owns",
      "Treat relapse as information, not failure",
      "The test: more dependent on you, or more confident in themselves?"]),
]


def glow_ring(w, h, colour, radius=18):
    img = Image.new("RGBA", (w + 44, h + 44), (0, 0, 0, 0))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).rounded_rectangle((22, 22, 22 + w, 22 + h), radius,
                                         fill=colour + (58,))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(18)))
    ImageDraw.Draw(img).rounded_rectangle((22, 22, 22 + w, 22 + h), radius,
                                          outline=colour + (235,), width=3)
    return img


def node_x(i, n=len(STAGES)):
    return X0 + (X1 - X0) * i / (n - 1)


def build(duration):
    tracks = []

    tracks.append(E.Track(C.kicker("COUNSELING IS A SEQUENCE, NOT A CHAT", T.AMBER),
                          124, 158, t0=0.6, dur=0.55, dy=18))
    tracks.append(E.Track(C.heading("THE FIVE STAGES", 50), 124, 194, t0=0.75, dur=0.7,
                          dy=26, clip=(110, 176, 1500, 258)))

    # ---------------- the path ----------------------------------------
    base_rail = Image.new("RGBA", (X1 - X0, 4), (255, 255, 255, 52))
    tracks.append(E.Track(base_rail, X0, PATH_Y - 2, t0=3.0, dur=0.3, ease="linear"))
    fill = Image.new("RGBA", (X1 - X0, 4), T.TEAL + (255,))
    tracks.append(E.Track(
        fill, X0, PATH_Y - 2, t0=3.1, dur=0.4, ease="linear", fade="none",
        clip=lambda t: (X0, PATH_Y - 8,
                        X0 + (X1 - X0) * E.ease_in_out_sine(
                            E.clamp((t - 3.1) / min(4.0, duration - 5))), PATH_Y + 8)))

    # ---------------- nodes -------------------------------------------
    for i, (num, name, sub, colour, t_in, t_out, _bullets) in enumerate(STAGES):
        x = node_x(i)
        dot = Image.new("RGBA", (34, 34), (0, 0, 0, 0))
        d = ImageDraw.Draw(dot)
        d.ellipse((0, 0, 33, 33), fill=(9, 16, 40, 255), outline=colour + (255,), width=3)
        tracks.append(E.Track(dot, x - 17, PATH_Y - 17, t0=4.2 + i * 0.22, dur=0.5,
                              dy=-18, ease="back"))
        num_t = E.text_layer([num], T.F(22, "black"), colour, tracking=1.0)
        tracks.append(E.Track(num_t, x - 17, PATH_Y + 32, t0=4.4 + i * 0.22, dur=0.5, dy=14))
        nm = E.text_layer([name], T.F(26, "black"), T.IVORY, tracking=2.4)
        tracks.append(E.Track(nm, x - 17, PATH_Y - 74, t0=4.5 + i * 0.22, dur=0.5, dy=14))
        sb = E.text_layer([sub], T.F(18, "medium"), (170, 186, 214), tracking=0.3)
        tracks.append(E.Track(sb, x - 17, PATH_Y - 108, t0=4.6 + i * 0.22, dur=0.5, dy=14))

        # spotlight halo on the active stage
        halo = glow_ring(78, 78, colour, radius=39)
        tracks.append(E.Track(halo, x - 61, PATH_Y - 61, t0=t_in, dur=0.55, fade="in",
                              t_out=t_out, out_dur=0.45, out_dy=0))

    # ---------------- detail plates -----------------------------------
    for i, (num, name, sub, colour, t_in, t_out, bullets) in enumerate(STAGES):
        w, h = 1672, 300
        box = C.card(w, h, colour, fill=(12, 22, 48, 218))
        d = ImageDraw.Draw(box)
        T.draw_text(d, (34, 26), f"STAGE {num}", T.F(19, "display2"), colour, tracking=3.4)
        T.draw_text(d, (34, 56), f"{name}  ·  {sub}", T.F(34, "black"), T.IVORY, tracking=0.8)
        d.rectangle((34, 116, w - 34, 118), fill=colour + (110,))
        tracks.append(E.Track(box, 124, 540, t0=t_in, dur=0.7, dy=40, ease="outquart",
                              t_out=t_out, out_dy=-26, out_dur=0.5))
        for j, b in enumerate(bullets):
            col = j % 2
            row = j // 2
            bullet = E.text_layer(["—  " + b], T.F(21, "medium"), (206, 219, 240),
                                  tracking=0.2)
            tracks.append(E.Track(bullet, 124 + 38 + col * 800, 540 + 146 + row * 52,
                                  t0=t_in + 2.0 + j * 0.5, dur=0.5, dy=14,
                                  t_out=t_out, out_dy=-16, out_dur=0.4))

    # ---------------- the illusion breaks ------------------------------
    crash = C.card(1672, 320, (255, 140, 120), fill=(14, 20, 46, 226))
    d = ImageDraw.Draw(crash)
    T.draw_text(d, (34, 26), "THE PROCESS IS NOT LINEAR", T.F(20, "display2"),
                (255, 140, 120), tracking=3.2)
    T.paragraph(crash, (34, 66),
                "Clients drift between stages. Ada can be in stage four, then her mother is "
                "readmitted and she is back in stage two for two sessions.",
                T.F(24, "regular"), (214, 226, 245), 1100, leading=1.42)
    d = ImageDraw.Draw(crash)
    d.rectangle((34, 196, 1140, 198), fill=(255, 140, 120, 110))
    T.draw_text(d, (34, 214), "That is not failure. That is life.",
                T.F(28, "black"), T.IVORY, tracking=0.4)
    T.draw_text(d, (34, 258), "Meet the person where they are, not where your session plan wanted them.",
                T.F(21, "medium"), (200, 214, 238), tracking=0.2)
    tracks.append(E.Track(crash, 124, 540, t0=294.0, dur=0.7, dy=40, ease="outquart"))

    # stage-error warning
    warn = C.chip("EARLY TECHNIQUE  ·  THE MOST COMMON STAGE ERROR", T.F(19, "semibold"),
                  (255, 140, 120), pad=(24, 12))
    tracks.append(E.Track(warn, 124, 900, t0=300.0, dur=0.6, dy=20))

    C.furniture(tracks, "05", MODULE, duration)
    return C.plate_bg(duration), tracks
