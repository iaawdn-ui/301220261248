"""
M-MHC motion engine.

Timeline model
--------------
A scene is a background image plus a list of `Track` objects. Each track holds a
pre-rendered RGBA layer and a motion description. At time t the engine asks every
track for its (x, y, alpha, clip) state and composites only what is visible.

Hard constraint, enforced by the API: there is no scale parameter anywhere in this
module. Motion is produced with translation, mask/clip reveal, opacity and rotation.
"""
from __future__ import annotations

import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import theme as T

# --------------------------------------------------------------------- easing
def clamp(x, lo=0.0, hi=1.0):
    return lo if x < lo else hi if x > hi else x


def ease_out_quart(p):
    return 1 - (1 - p) ** 4


def ease_out_cubic(p):
    return 1 - (1 - p) ** 3


def ease_out_quint(p):
    return 1 - (1 - p) ** 5


def ease_in_out_sine(p):
    return -(math.cos(math.pi * p) - 1) / 2


def ease_out_back(p, s=1.08):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


EASES = {
    "outquart": ease_out_quart,
    "outcubic": ease_out_cubic,
    "outquint": ease_out_quint,
    "inout": ease_in_out_sine,
    "back": ease_out_back,
    "linear": lambda p: p,
}


# --------------------------------------------------------------------- tracks
class Track:
    """One animated layer.

    t0        start time (s)
    dur       motion duration (s)
    dx, dy    displacement at t0 -> 0 at t0+dur  (translation only)
    fade      'in' | 'none' | 'out' | 'inout'
    clip      optional (x0, y0, x1, y1) reveal window in canvas coordinates
    hold      after the motion, keep drifting by (drift_x, drift_y) pixels/second
    """

    def __init__(self, img: Image.Image, x=0, y=0, t0=0.0, dur=0.8, dx=0, dy=0,
                 ease="outquart", fade="in", alpha=1.0, clip=None, stagger=0.0,
                 drift=(0.0, 0.0), t_out=None, out_dur=0.5, out_dy=-18, out_dx=0,
                 pos=None):
        self.img = img
        self.x, self.y = x, y
        self.t0, self.dur = t0, max(0.001, dur)
        self.dx, self.dy = dx, dy
        self.ease = EASES.get(ease, ease_out_quart)
        self.fade = fade
        self.alpha = alpha
        self.clip = clip
        self.stagger = stagger
        self.drift = drift
        self.t_out, self.out_dur = t_out, out_dur
        self.out_dy, self.out_dx = out_dy, out_dx
        self.pos = pos

    def state(self, t):
        if t < self.t0:
            return None
        if self.pos is not None:
            x, y = self.pos(t)
            a = self.alpha * clamp((t - self.t0) / min(0.45, max(self.dur, 0.001)))
            if self.t_out is not None and t >= self.t_out:
                q = clamp((t - self.t_out) / self.out_dur)
                a *= 1 - q
                y += self.out_dy * q
                if q >= 1:
                    return None
            return (x, y, a) if a > 0.004 else None
        p = clamp((t - self.t0) / self.dur)
        e = self.ease(p)
        x = self.x + self.dx * (1 - e)
        y = self.y + self.dy * (1 - e)
        a = self.alpha
        if self.fade == "in":
            a *= clamp((t - self.t0) / min(0.45, self.dur))
        elif self.fade == "inout":
            a *= clamp((t - self.t0) / min(0.45, self.dur))
        if self.t_out is not None and t >= self.t_out:
            q = clamp((t - self.t_out) / self.out_dur)
            a *= 1 - q
            y += self.out_dy * q
            x += self.out_dx * q
            if q >= 1:
                return None
        if self.drift != (0.0, 0.0):
            x += self.drift[0] * (t - self.t0)
            y += self.drift[1] * (t - self.t0)
        if a <= 0.004:
            return None
        return x, y, a


def with_alpha(img: Image.Image, a: float) -> Image.Image:
    """Multiply a layer's alpha channel (cheap, bbox only)."""
    if a >= 0.999:
        return img
    arr = np.array(img)
    arr[:, :, 3] = (arr[:, :, 3].astype(np.float32) * a).astype(np.uint8)
    return Image.fromarray(arr)


# --------------------------------------------------------------------- text layers
def text_layer(lines, font, fill, tracking=0.0, leading=1.14, pad=8):
    """Pre-render one or more lines into a single tight RGBA layer."""
    probe = ImageDraw.Draw(Image.new("L", (8, 8)))
    ws = [T.text_width(probe, ln, font, tracking) for ln in lines]
    w = int(max(ws)) + pad * 2
    lh = int(font.size * leading)
    h = lh * len(lines) + pad * 2
    img = Image.new("RGBA", (max(w, 4), max(h, 4)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        T.draw_text(d, (pad, pad + i * lh), ln, font, fill, tracking)
    return img


def word_layers(words, font, fill, start_xy, tracking=0.0, gap=None, pad=6):
    """Render each word separately (for the Letterpress Rise) and return a list of
    (image, x, y) at final resting position."""
    probe = ImageDraw.Draw(Image.new("L", (8, 8)))
    gap = font.size * 0.30 if gap is None else gap
    out, x, y = [], start_xy[0], start_xy[1]
    for wd in words:
        img = text_layer([wd], font, fill, tracking, pad=pad)
        ink = img.split()[3].getbbox()          # measured ink, not the em box
        ink_bottom = ink[3] if ink else img.height - pad
        out.append((img, x - pad, y - pad, ink_bottom))
        x += T.text_width(probe, wd, font, tracking) + gap
    return out


# --------------------------------------------------------------------- render
def render(base_fn, tracks, duration, out_path, audio=None, fps=T.FPS,
           progress=None, verbose=True, crf=19):
    """Render a scene. base_fn(t) -> RGBA 1920x1080 canvas."""
    w, h = T.W, T.H
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
           "-r", str(fps), "-i", "-"]
    if audio and os.path.exists(audio):
        cmd += ["-i", audio, "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    n = int(round(duration * fps))
    static = None
    prev_base = None
    for f in range(n):
        t = f / fps
        b = base_fn(t)
        if prev_base is not None and b is prev_base[0]:
            canvas = prev_base[1].copy()
        else:
            canvas = b.copy()
            prev_base = (b, b)
        for tr in tracks:
            st = tr.state(t)
            if st is None:
                continue
            x, y, a = st
            layer = tr.img
            cl = tr.clip(t) if callable(tr.clip) else tr.clip
            if cl:
                cx0, cy0, cx1, cy1 = cl
                sx, sy = int(max(0, cx0 - x)), int(max(0, cy0 - y))
                ex, ey = int(min(layer.width, cx1 - x)), int(min(layer.height, cy1 - y))
                if ex <= sx or ey <= sy:
                    continue
                layer = layer.crop((sx, sy, ex, ey))
                x, y = x + sx, y + sy
            if a < 0.999:
                layer = with_alpha(layer, a)
            canvas.alpha_composite(layer, (int(round(x)), int(round(y))))
        proc.stdin.write(canvas.convert("RGB").tobytes())
        if verbose and f % fps == 0 and progress:
            progress(f // fps, duration)
    proc.stdin.close()
    proc.wait()
    return out_path


# --------------------------------------------------------------------- measure
def media_duration(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path],
                         capture_output=True, text=True).stderr
    import re
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", out)
    if not m:
        return 0.0
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
