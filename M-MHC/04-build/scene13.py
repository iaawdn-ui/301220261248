"""
SCENE 13 — Close and credits.  (~0:49)

Light dissolve out of the lecture into a quiet closing card. The author credit is
set large and held for the final six seconds.
"""
from PIL import Image, ImageDraw, ImageFilter

import common as C
import engine as E
import theme as T

MODULE = "Close  ·  Credits"


def build(duration):
    tracks = []

    # closing statement
    thanks = E.text_layer(["Thank you"], T.F(96, "serifit"), T.IVORY, tracking=1.0)
    tracks.append(E.Track(thanks, (T.W - thanks.width) // 2, 300, t0=1.0, dur=0.9,
                          dy=40, ease="outquart"))

    line1 = E.text_layer(["for your attention throughout this lecture"],
                         T.F(28, "medium"), (198, 212, 236), tracking=1.0)
    tracks.append(E.Track(line1, (T.W - line1.width) // 2, 448, t0=2.4, dur=0.7, dy=22))

    rule = Image.new("RGBA", (420, 3), T.TEAL + (255,))
    tracks.append(E.Track(rule, (T.W - 420) // 2, 520, t0=3.6, dur=0.55, ease="outcubic",
                          fade="none",
                          clip=lambda t: (int((T.W - 420) / 2), 514,
                                          int((T.W - 420) / 2) + 420 * E.ease_out_cubic(
                                              E.clamp((t - 3.6) / 0.55)), 526)))

    # programme block
    prog = E.text_layer(["MASTER IN MENTAL HEALTH COUNSELING"],
                        T.F(26, "display2"), T.TEAL, tracking=5.0)
    tracks.append(E.Track(prog, (T.W - prog.width) // 2, 566, t0=4.6, dur=0.7, dy=20))

    lecture = E.text_layer(["Fundamentals of Mental Health Counseling"],
                           T.F(34, "semibold"), T.IVORY, tracking=0.6)
    tracks.append(E.Track(lecture, (T.W - lecture.width) // 2, 612, t0=5.2, dur=0.7, dy=20))

    # the locked institutional credit — the last thing to arrive, held to the end
    plaque = Image.new("RGBA", (1240, 132), (0, 0, 0, 0))
    d = ImageDraw.Draw(plaque)
    d.rounded_rectangle((0, 0, 1239, 131), 16, fill=(10, 18, 44, 196),
                        outline=(232, 189, 110, 110), width=1)
    d.rounded_rectangle((0, 0, 1239, 5), 2, fill=T.AMBER + (235,))
    credit_f = T.F(30, "black")
    cw = T.text_width(d, T.CREDIT, credit_f, 3.4)
    T.draw_text(d, ((1240 - cw) / 2, 48), T.CREDIT, credit_f, T.IVORY, tracking=3.4)
    tracks.append(E.Track(plaque, (T.W - 1240) // 2, 700, t0=7.2, dur=0.8, dy=34,
                          ease="outquart"))

    city = E.text_layer(["SHIRLEY, NEW YORK  ·  USA"], T.F(21, "medium"),
                        (168, 184, 214), tracking=3.2)
    tracks.append(E.Track(city, (T.W - city.width) // 2, 848, t0=8.6, dur=0.7, dy=18))

    C.furniture(tracks, "13", MODULE, duration)
    return C.flat_bg((7, 12, 30), 226, duration), tracks
