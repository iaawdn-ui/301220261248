"""Builds the 1920x1080 lecture cover (and a 1280x720 variant) from the photoreal plate."""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
import theme as T

SRC = os.path.join(T.IMAGES, "00-cover-raw.png")


def left_scrim(size, colour=(9, 16, 40)):
    """Fast smooth horizontal->diagonal scrim: small gradient resized up."""
    sw, sh = 240, 135
    g = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    px = g.load()
    for y in range(sh):
        for x in range(sw):
            t = (x / sw) * 0.86 + (y / sh) * 0.34
            a = max(0.0, min(1.0, 1.30 - t * 1.46))
            px[x, y] = colour + (int(252 * (a ** 1.25)),)
    return g.resize(size, Image.LANCZOS)


def bottom_scrim(size):
    sw, sh = 8, 135
    g = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    px = g.load()
    for y in range(sh):
        t = y / sh
        a = max(0.0, (t - 0.52) / 0.48) ** 1.5
        for x in range(sw):
            px[x, y] = (7, 12, 30, int(232 * a))
    return g.resize(size, Image.LANCZOS)


def fit(d, txt, weight, max_w, start, track=0.0):
    s = start
    while s > 30:
        f = T.F(s, weight)
        if T.text_width(d, txt, f, track) <= max_w:
            return f
        s -= 2
    return T.F(30, weight)


def build(w=1920, h=1080, out="cover-1920x1080.png"):
    k = w / 1920
    src = Image.open(SRC).convert("RGB")
    s = max(w / src.width, h / src.height)
    src = src.resize((int(src.width * s) + 1, int(src.height * s) + 1), Image.LANCZOS)
    img = src.crop(((src.width - w) // 2, (src.height - h) // 2,
                    (src.width - w) // 2 + w, (src.height - h) // 2 + h)).convert("RGBA")

    img.alpha_composite(left_scrim((w, h)))
    img.alpha_composite(bottom_scrim((w, h)))
    img = img.filter(ImageFilter.GaussianBlur(0))

    d = ImageDraw.Draw(img)
    x0 = int(112 * k)
    col = int(960 * k)

    # eyebrow -------------------------------------------------------------
    y = int(232 * k)
    T.draw_text(d, (x0, y), "MASTER IN MENTAL HEALTH COUNSELING",
                T.F(int(23 * k), "semibold"), T.TEAL, tracking=5.2 * k)
    y += int(52 * k)
    d.rounded_rectangle((x0, y, x0 + int(132 * k), y + int(4 * k)), int(2 * k), fill=T.AMBER)

    # title ---------------------------------------------------------------
    y += int(46 * k)
    f_top = fit(d, "FUNDAMENTALS OF", "semibold", col, int(46 * k), 9 * k)
    T.draw_text(d, (x0, y), "FUNDAMENTALS OF", f_top, (222, 232, 248), tracking=9 * k)
    y += int(76 * k)

    f_big = fit(d, "MENTAL HEALTH", "black", int(col * 0.94), int(126 * k), 1.0)
    T.draw_text(d, (x0, y), "MENTAL HEALTH", f_big, T.IVORY, tracking=1.0)
    y += int(f_big.size * 1.06)

    f_big2 = fit(d, "COUNSELING", "black", int(col * 0.94), int(126 * k), 1.0)
    # teal gradient sweep on the final word
    word = "COUNSELING"
    wl = Image.new("RGBA", (int(T.text_width(d, word, f_big2) + 40), int(f_big2.size * 1.6)),
                   (0, 0, 0, 0))
    wd = ImageDraw.Draw(wl)
    T.draw_text(wd, (0, 0), word, f_big2, (255, 255, 255), tracking=1.0)
    grad = T.hgrad(wl.size, T.TEAL, (108, 232, 214))
    mask = wl.split()[3]
    grad.putalpha(mask)
    img.alpha_composite(grad, (x0, y))
    d = ImageDraw.Draw(img)
    y += int(f_big2.size * 1.18)

    # subtitle ------------------------------------------------------------
    y += int(16 * k)
    T.draw_text(d, (x0, y), "A FULL VIDEO LECTURE  ·  60+ MINUTES  ·  1080p",
                T.F(int(27 * k), "medium"), (206, 219, 240), tracking=2.2 * k)

    # credential block ----------------------------------------------------
    by = int(838 * k)
    T.panel(img, (x0, by, x0 + int(760 * k), by + int(104 * k)),
            (10, 18, 44, 168), radius=int(18 * k), shadow=True,
            shadow_alpha=110, blur=int(24 * k), offset=int(10 * k),
            outline=(255, 255, 255, 40), outline_w=max(1, int(2 * k)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, by, x0 + int(6 * k), by + int(104 * k)), int(3 * k), fill=T.AMBER)
    T.draw_text(d, (x0 + int(34 * k), by + int(24 * k)), "TRIUNE BIBLICAL UNIVERSITY",
                T.F(int(26 * k), "bold"), T.IVORY, tracking=2.8 * k)
    T.draw_text(d, (x0 + int(34 * k), by + int(64 * k)), "GLOBAL EXTENSION, USA  ·  SHIRLEY, NEW YORK",
                T.F(int(19 * k), "medium"), (176, 192, 220), tracking=1.9 * k)

    # footer credit (locked) ---------------------------------------------
    fy = h - int(58 * k)
    T.draw_text(d, (x0, fy), "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA",
                T.F(int(18 * k), "semibold"), (150, 168, 200), tracking=2.4 * k)

    # thin premium frame edge
    d.rectangle((0, 0, w - 1, h - 1), outline=(255, 255, 255, 22), width=max(1, int(2 * k)))

    out_path = os.path.join(T.IMAGES, out)
    img.convert("RGB").save(out_path, quality=96)
    print("wrote", out_path)
    return out_path


if __name__ == "__main__":
    build(1920, 1080, "00-cover-1920x1080.png")
    build(1280, 720, "00-cover-1280x720.png")
