"""1080p lecture renderer — locked frame (NO zoom), presentation-style entrances,
stroke-draw-on animated diagrams, varied transitions, persistent footer credit.
"""
import os, sys, math, re, json, subprocess, shutil, time
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import diagrams as D
from slides import SLIDES, FOOTER, COURSE

W, H, FPS = 1920, 1080, 30
ANIM_FRAMES = 36           # 1.2 s entrance / transition at 30 fps
TRANS = 0.30               # portion of entrance used for slide-to-slide transition

NAVY, NAVY2, TEAL, TEAL_L = D.NAVY, D.NAVY2, D.TEAL, D.TEAL_L
AMBER, AMBER_L, CORAL, CORAL_L = D.AMBER, D.AMBER_L, D.CORAL, D.CORAL_L
INK, MUTED, WHITE, CLOUD, LINE = D.INK, D.MUTED, D.WHITE, D.CLOUD, D.LINE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FFMPEG = None

def ffmpeg():
    global FFMPEG
    if FFMPEG is None:
        import imageio_ffmpeg
        FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
    return FFMPEG

def f(size, bold=False):
    return D.font(size, bold)

def ease(v):
    return D.ease(v)

def step(p, start, dur=0.28):
    return ease((p - start) / dur)

def media_duration(path):
    p = subprocess.run([ffmpeg(), "-i", path], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", p.stderr)
    if not m: return 0.0
    return int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3))

# ---------------------------------------------------------------- BACKGROUNDS
_GRAD_CACHE = {}
def gradient(top, bottom):
    key = (top, bottom)
    if key in _GRAD_CACHE: return _GRAD_CACHE[key].copy()
    strip = Image.new("RGB", (1, H))
    px = strip.load()
    for y in range(H):
        t = y / (H - 1)
        px[0, y] = tuple(int(top[i]*(1-t) + bottom[i]*t) for i in range(3))
    img = strip.resize((W, H), Image.Resampling.BILINEAR).convert("RGBA")
    _GRAD_CACHE[key] = img
    return img.copy()

def ambient(d, p, dark=False):
    """Slow translation ONLY — no scale, no zoom. Kept in margins so content stays pristine."""
    c = (255, 255, 255, 7) if dark else (14, 138, 138, 7)
    c2 = (242, 169, 59, 10) if dark else (242, 169, 59, 8)
    shift = int(24 * p)
    # top-right accent stays right of the module label (ends at x = W-64) and below it
    d.ellipse((1876 + shift, -240, 2180 + shift, 70), fill=c2)
    d.ellipse((-190 - shift, 960, 110 - shift, 1260), fill=c)
    for i in range(2):
        x = 1976 + i*44 - shift
        d.line((x, 0, x - 64, 118), fill=c2, width=2)

def build_background(slide, p):
    kind = slide["kind"]
    if kind == "cover":
        img = gradient((12, 28, 52), (18, 46, 78))
        path = os.path.join(ROOT, slide.get("image", "assets/cover-art-hyperphotorealistic.png"))
        if os.path.exists(path):
            photo = Image.open(path).convert("RGBA")
            # cover-fit (fixed, no zoom over time)
            pw, ph = photo.size
            scale = max(W / pw, H / ph)
            nw, nh = int(pw*scale), int(ph*scale)
            photo = photo.resize((nw, nh), Image.Resampling.LANCZOS)
            photo = photo.crop((max(0,(nw-W)//2), max(0,(nh-H)//2),
                                max(0,(nw-W)//2)+W, max(0,(nh-H)//2)+H))
            # dark gradient veil on left half for legible title lockup
            veil = Image.new("RGBA", (W, H), (0,0,0,0))
            vd = ImageDraw.Draw(veil)
            for x in range(int(W*0.72)):
                alpha = int(238 * (1 - x/(W*0.72)) ** 0.85)
                vd.line((x, 0, x, H), fill=(10, 26, 48, alpha))
            # top scrim for persistent chrome legibility
            for y in range(0, 110):
                a = int(140 * (1 - y/110))
                vd.line((0, y, W, y), fill=(8, 22, 42, a))
            # subtle bottom dark strip for footer legibility
            for y in range(H-130, H):
                a = int(150*(y-(H-130))/130)
                vd.line((0, y, W, y), fill=(8, 22, 42, a))
            photo.alpha_composite(veil)
            img = photo
        D_ = ImageDraw.Draw(img, "RGBA")
        ambient(D_, p, dark=True)
        return img
    if kind == "section_opener" or kind == "closing":
        img = gradient((13, 34, 62), (20, 62, 96))
        if slide.get("image"):
            path = os.path.join(ROOT, slide["image"])
            if os.path.exists(path):
                photo = Image.open(path).convert("RGBA")
                pw, ph = photo.size
                scale = max(W / pw, H / ph)
                nw, nh = int(pw*scale), int(ph*scale)
                photo = photo.resize((nw, nh), Image.Resampling.LANCZOS)
                photo = photo.crop((max(0,(nw-W)//2), max(0,(nh-H)//2),
                                    max(0,(nw-W)//2)+W, max(0,(nh-H)//2)+H))
                veil = Image.new("RGBA", (W, H), (0,0,0,0))
                vd = ImageDraw.Draw(veil)
                for x in range(W):
                    a = int(242 * (1 - x/W) ** 0.7)
                    vd.line((x, 0, x, H), fill=(11, 30, 56, a))
                for y in range(0, 110):
                    a = int(140 * (1 - y/110))
                    vd.line((0, y, W, y), fill=(8, 22, 42, a))
                for y in range(H-130, H):
                    a = int(160*(y-(H-130))/130)
                    vd.line((0, y, W, y), fill=(8, 22, 42, a))
                photo.alpha_composite(veil)
                img = photo
        D_ = ImageDraw.Draw(img, "RGBA")
        ambient(D_, p, dark=True)
        return img
    img = gradient((250, 252, 255), (236, 243, 250))
    D_ = ImageDraw.Draw(img, "RGBA")
    D_.rectangle((0, 0, W, 10), fill=rgba(NAVY, 1.0))
    D_.rectangle((0, 0, 330, 10), fill=rgba(TEAL, 1.0))
    ambient(D_, p, dark=False)
    return img

def rgba(c, a):
    return (c[0], c[1], c[2], int(max(0, min(1, a)) * 255))

def wrap(draw, text, font, maxw):
    return D.wrapped(draw, text, font, maxw)

# ---------------------------------------------------------------- CHROME
def draw_chrome(d, slide, p, total_slides, dark=False):
    a = step(p, 0.02, 0.20)
    fg = WHITE if dark else MUTED
    fgc = WHITE if dark else NAVY
    d.rectangle((64, 44, 80, 60), fill=rgba(TEAL, a))
    d.text((94, 40), COURSE, font=f(18, True), fill=rgba(fgc, a*0.92))
    rt = f"MODULE {slide['module']}  ·  FUNDAMENTALS OF COUNSELING THEORIES"
    tw = d.textlength(rt, font=f(16, True))
    d.text((W - 64 - tw, 43), rt, font=f(16, True), fill=rgba(fg, a*0.85))
    d.line((64, 84, W-64, 84), fill=rgba(fg, a*0.18), width=2)
    # progress rail
    d.rectangle((0, 1014, W, 1018), fill=rgba(fg, a*0.16))
    frac = (slide["id"] + step(p, 0.1, 0.6)) / max(1, total_slides)
    d.rectangle((0, 1014, int(W*frac), 1018), fill=rgba(TEAL, a))
    # footer bar — exact author credit on EVERY slide
    d.rectangle((0, 1018, W, H), fill=rgba((9, 24, 45), a))
    d.text((64, 1038), FOOTER, font=f(20, True), fill=rgba(WHITE, a))
    num = f"{slide['id']+1:03d} / {total_slides:03d}"
    nw = d.textlength(num, font=f(18, True))
    d.text((W-64-nw, 1040), num, font=f(18, True), fill=rgba((180, 205, 228), a))

def draw_header(d, slide, p, dark=False):
    a = step(p, 0.14, 0.24)
    dy = int((1-a) * 22)
    kc = AMBER if dark else TEAL
    tc = WHITE if dark else NAVY
    d.text((96, 132 + dy), slide["kicker"], font=f(21, True), fill=rgba(kc, a))
    lines = wrap(d, slide["title"], f(54, True), 1680)
    for i, ln in enumerate(lines[:2]):
        d.text((96, 178 + dy + i*68), ln, font=f(54, True), fill=rgba(tc, a))
    # underline draw-on (left to right, no scale)
    ul = step(p, 0.24, 0.30)
    y = 178 + dy + len(lines[:2])*68 + 4
    d.rectangle((96, y, 96 + int(520*ul), y+5), fill=rgba(TEAL if not dark else AMBER, a))
    return y + 36

# ---------------------------------------------------------------- SLIDE BODIES
def draw_cover(d, slide, p):
    a = step(p, 0.12, 0.30)
    dy = int((1-a)*26)
    d.text((96, 160+dy), "GRADUATE LECTURE  ·  FULL LENGTH", font=f(22, True), fill=rgba(AMBER, a))
    for i, ln in enumerate(["Fundamentals of", "Counseling Theories"]):
        d.text((96, 215+dy+i*88), ln, font=f(70, True), fill=rgba(WHITE, a))
    ul = step(p, 0.22, 0.30)
    d.rectangle((96, 400+dy, 96+int(620*ul), 406+dy), fill=rgba(TEAL, a))
    d.text((96, 435+dy), slide["subtitle"], font=f(27), fill=rgba((220, 236, 248), a))
    d.text((96, 490+dy), COURSE, font=f(22, True), fill=rgba(AMBER, a))
    # Encomium — INTRO SCENE ONLY
    ab = step(p, 0.40, 0.32)
    d.rounded_rectangle((96, 560, 960, 790), radius=16,
                        fill=rgba((8, 26, 48), ab*0.88), outline=rgba(AMBER, ab*0.6), width=2)
    d.text((124, 582), "ACADEMIC TRIBUTE", font=f(18, True), fill=rgba(AMBER, ab))
    for j, ln in enumerate(wrap(d, slide["tribute"], f(20), 810)[:6]):
        d.text((124, 618+j*28), ln, font=f(20), fill=rgba(WHITE, ab*0.96))
    for i, b in enumerate(slide.get("bullets", [])):
        ai = step(p, 0.68 + i*0.08)
        d.ellipse((96, 830+i*42, 108, 842+i*42), fill=rgba(TEAL, ai))
        d.text((126, 822+i*42), b, font=f(21), fill=rgba((224, 238, 250), ai))

def draw_section_opener(d, slide, p):
    y = draw_header(d, slide, p, dark=True)
    for i, b in enumerate(slide.get("bullets", [])):
        a = step(p, 0.30 + i*0.13)
        dx = int((1-a)*26)
        d.rounded_rectangle((96+dx, y+40+i*88, 940+dx, y+112+i*88), radius=12,
                            fill=rgba((255,255,255), a*0.09), outline=rgba((255,255,255), a*0.2), width=1)
        d.rectangle((96+dx, y+40+i*88, 104+dx, y+112+i*88), fill=rgba(AMBER, a))
        for j, ln in enumerate(wrap(d, b, f(25), 790)[:2]):
            d.text((132+dx, y+56+i*88+j*32), ln, font=f(25), fill=rgba(WHITE, a))

def draw_content(d, slide, p):
    y = draw_header(d, slide, p)
    bullets = slide.get("bullets", [])
    has_ex = bool(slide.get("example"))
    has_tk = bool(slide.get("takeaway"))
    ex_lines, ex_h = [], 0
    if has_ex:
        ex_lines = wrap(d, slide["example"], f(23), 1640)[:3]
        ex_h = max(112, 74 + len(ex_lines)*31 + 18)
    bottom = 1000 - (92 if has_tk else 0) - ((12 + ex_h + 18) if has_ex else 0)
    avail = bottom - (y + 20)
    n = max(1, len(bullets))
    row_h = min(104, avail / n)
    for i, b in enumerate(bullets):
        a = step(p, 0.26 + i*0.10)
        dy = int((1-a) * 24)
        by = int(y + 16 + i*row_h) + dy
        box_h = int(row_h - 12)
        D.box(d, 96, by, 1728, box_h, a, fill=WHITE, outline=LINE, radius=12, accent=TEAL if i%2==0 else AMBER)
        lines = wrap(d, b, f(27), 1620)
        for j, ln in enumerate(lines[:2]):
            d.text((130, by + max(14, (box_h - len(lines[:2])*36)//2) + j*36),
                   ln, font=f(27), fill=rgba(INK, a))
    if has_ex:
        a = step(p, 0.72, 0.26)
        dx = int((1-a)*40)
        ex_top = 1000 - (92 if has_tk else 0) - 12 - ex_h
        D.box(d, 96+dx, ex_top, 1728, ex_h, a,
              fill=AMBER_L, outline=(238, 206, 150), radius=14, accent=AMBER)
        d.text((134+dx, ex_top+16), "EVERYDAY EXAMPLE", font=f(17, True), fill=rgba((168, 108, 20), a))
        for j, ln in enumerate(ex_lines):
            d.text((134+dx, ex_top+50+j*31), ln, font=f(23), fill=rgba(INK, a))
    if has_tk:
        a = step(p, 0.84, 0.20)
        d.rounded_rectangle((96, 906, 1824, 986), radius=12, fill=rgba(TEAL, a))
        d.text((130, 918), "REMEMBER THIS", font=f(16, True), fill=rgba((215, 246, 246), a))
        d.text((130, 944), slide["takeaway"], font=f(24, True), fill=rgba(WHITE, a))

def draw_diagram(d, slide, p):
    y = draw_header(d, slide, p)
    fn = D.DIAGRAMS.get(slide.get("diagram"))
    if fn:
        fn(d, p)
    if slide.get("caption"):
        a = step(p, 0.82, 0.20)
        d.rounded_rectangle((96, 932, 1824, 990), radius=12,
                            fill=rgba((232, 241, 248), a), outline=rgba(LINE, a), width=1)
        d.text((130, 948), slide["caption"], font=f(22, True), fill=rgba(NAVY, a))

def draw_example(d, slide, p):
    draw_header(d, slide, p)
    panels = [("EVERYDAY SITUATION", slide.get("situation",""), CORAL_L, CORAL),
              ("WHAT THE THEORY ASKS", slide.get("analysis",""), TEAL_L, TEAL),
              ("TRY THIS IN PRACTICE", slide.get("action",""), AMBER_L, AMBER)]
    bodies = [wrap(d, b, f(28), 1620)[:3] for _, b, _, _ in panels]
    heights = [max(132, 68 + len(bl)*38 + 28) for bl in bodies]
    gap = 26
    top = 340 + max(0, (600 - sum(heights) - gap*2) // 2)
    yy = top
    for i, (t, body, bg, c) in enumerate(panels):
        a = step(p, 0.24 + i*0.18)
        dx = int((1-a)*44)
        x = 96 + dx
        y = yy
        D.box(d, x, y, 1728, heights[i], a, fill=bg, outline=LINE, radius=14, accent=c)
        d.text((x+36, y+20), t, font=f(19, True), fill=rgba(c, a))
        for j, ln in enumerate(bodies[i]):
            d.text((x+36, y+62+j*38), ln, font=f(28), fill=rgba(INK, a))
        yy += heights[i] + gap

def draw_comparison(d, slide, p):
    draw_header(d, slide, p)
    cols = slide.get("columns", [])
    n = max(1, len(cols))
    gap = 22
    cw = (1728 - gap*(n-1)) // n
    colors = [NAVY, TEAL, AMBER, CORAL]
    bodies = [wrap(d, body, f(23), cw-48)[:7] for _, body in cols]
    need = max([110 + len(b)*38 + 28 for b in bodies] or [260])
    card_h = max(240, min(470, need))
    y0 = 340 + max(0, (520 - card_h) // 2)
    for i, (head, body) in enumerate(cols):
        a = step(p, 0.24 + i*0.14)
        dy = int((1-a)*26)
        x = 96 + i*(cw+gap)
        y = y0 + dy
        c = colors[i % len(colors)]
        D.box(d, x, y, cw, card_h, a, fill=WHITE, outline=LINE, radius=14)
        d.rounded_rectangle((x, y, x+cw, y+78), radius=14, fill=rgba(c, a))
        d.text((x+24, y+22), head, font=f(23, True), fill=rgba(INK if c==AMBER else WHITE, a))
        for j, ln in enumerate(bodies[i]):
            d.text((x+24, y+110+j*38), ln, font=f(23), fill=rgba(INK, a))
    if slide.get("caption"):
        a = step(p, 0.82, 0.20)
        d.rounded_rectangle((96, 880, 1824, 960), radius=12, fill=rgba(TEAL_L, a))
        d.text((130, 908), slide["caption"], font=f(24, True), fill=rgba(NAVY, a))

def draw_closing(d, slide, p):
    a = step(p, 0.14, 0.30)
    dy = int((1-a)*24)
    d.text((96, 220+dy), "Fundamentals of", font=f(66, True), fill=rgba(WHITE, a))
    d.text((96, 305+dy), "Counseling Theories", font=f(66, True), fill=rgba(WHITE, a))
    ul = step(p, 0.24, 0.30)
    d.rectangle((96, 400+dy, 96+int(620*ul), 406+dy), fill=rgba(AMBER, a))
    d.text((96, 445+dy), slide["subtitle"], font=f(28), fill=rgba((220,236,248), a))
    for i, b in enumerate(slide.get("bullets", [])):
        ai = step(p, 0.42 + i*0.12)
        d.text((96, 540+i*52), "•  " + b, font=f(25), fill=rgba(WHITE, ai))
    ab = step(p, 0.72, 0.24)
    d.text((96, 800), "Thank you for studying with us.", font=f(32, True), fill=rgba(AMBER, ab))
    d.text((96, 855), FOOTER, font=f(22, True), fill=rgba((220,236,248), ab))

# ---------------------------------------------------------------- COMPOSITE
def slide_frame(slide, p, total_slides, prev_img=None):
    base = build_background(slide, p)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    dark = slide["kind"] in ("cover", "section_opener", "closing")
    k = slide["kind"]
    if k == "cover": draw_cover(d, slide, p)
    elif k == "section_opener": draw_section_opener(d, slide, p)
    elif k == "content": draw_content(d, slide, p)
    elif k == "diagram": draw_diagram(d, slide, p)
    elif k == "example": draw_example(d, slide, p)
    elif k == "comparison": draw_comparison(d, slide, p)
    elif k == "closing": draw_closing(d, slide, p)
    draw_chrome(d, slide, p, total_slides, dark=dark)
    base.alpha_composite(ov)

    # Transition over previous slide's final frame — translation / wipe / dissolve only
    if prev_img is not None and p < TRANS:
        e = ease(p / TRANS)
        trans = ["push", "wipe", "dissolve", "split"][slide["id"] % 4]
        if trans == "push":
            out = Image.new("RGBA", (W, H), (0,0,0,255))
            out.paste(prev_img, (-int(W*e), 0))
            out.paste(base, (W - int(W*e), 0))
            base = out
        elif trans == "wipe":
            edge = int(W*e)
            out = prev_img.copy()
            out.paste(base.crop((0, 0, edge, H)), (0, 0))
            d2 = ImageDraw.Draw(out, "RGBA")
            d2.rectangle((edge-3, 0, edge+3, H), fill=rgba(TEAL, 0.9))
            base = out
        elif trans == "dissolve":
            base = Image.blend(prev_img.convert("RGBA"), base, e)
        elif trans == "split":
            out = prev_img.copy()
            half = W//2
            le = int(half*e); re = W - int(half*e)
            out.paste(base.crop((0, 0, le, H)), (0, 0))
            out.paste(base.crop((re, 0, W, H)), (re, 0))
            base = out
    return base.convert("RGB")

# ---------------------------------------------------------------- TIMELINE
def get_all_text():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    parts = []
    for i in range(1, 6):
        m = __import__(f"script_part{i}")
        parts.extend(m.CHUNKS)
    return [""] + parts   # index 0 = intro clip

def build_timeline(audio_dir=None):
    """Assign each slide a start and duration driven by real narration audio."""
    texts = get_all_text()
    durs = {}
    for c in range(len(texts)):
        path = os.path.join(audio_dir or os.path.join(ROOT, "audio"), f"seg_{c:03d}.mp3")
        if os.path.exists(path):
            durs[c] = media_duration(path)
        else:
            durs[c] = len(texts[c]) / 1008.0 * 60.0 if texts[c] else 30.0
    # group slides by chunk
    groups = {}
    for s in SLIDES:
        groups.setdefault(s["chunk"], []).append(s)
    timeline = []
    for c, slides in sorted(groups.items()):
        base = durs.get(c, 30.0) + 1.2
        extra = sum(3.5 for s in slides if s["kind"] == "diagram")
        total = (base + extra) * 1.14
        weights = [1.25 if s["kind"] == "diagram" else (0.9 if s["kind"] in ("example","comparison") else 1.0)
                   for s in slides]
        sw = sum(weights)
        acc = 0.0
        for s, w in zip(slides, weights):
            dur = max(7.0, total * w / sw)
            timeline.append(dict(slide=s, duration=round(dur, 3), chunk=c))
            acc += dur
    t = 0.0
    for item in timeline:
        item["start"] = round(t, 3)
        t += item["duration"]
    return timeline, t

def encode_frames(frames, out_path, crf=20):
    cmd = [ffmpeg(), "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "fast", "-crf", str(crf),
           "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fr in frames:
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    rc = p.wait()
    if rc: raise RuntimeError(f"ffmpeg frame encode failed ({rc}) for {out_path}")

def encode_hold(still_path, duration, out_path):
    cmd = [ffmpeg(), "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS),
           "-i", still_path, "-t", f"{duration:.3f}",
           "-c:v", "libx264", "-preset", "slow", "-crf", "22",
           "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", out_path]
    subprocess.run(cmd, check=True)

def render(timeline, seg_dir, max_slides=None, log=print):
    os.makedirs(seg_dir, exist_ok=True)
    n = len(timeline) if max_slides is None else min(max_slides, len(timeline))
    parts = []
    prev = None
    for i, item in enumerate(timeline[:n]):
        s = item["slide"]
        anim_path = os.path.join(seg_dir, f"anim_{i:03d}.mp4")
        hold_path = os.path.join(seg_dir, f"hold_{i:03d}.mp4")
        still_path = os.path.join(seg_dir, f"still_{i:03d}.png")
        frames = [slide_frame(s, (k+1)/ANIM_FRAMES, len(SLIDES), prev) for k in range(ANIM_FRAMES)]
        final = frames[-1]
        final.save(still_path)
        anim_dur = ANIM_FRAMES / FPS
        hold_dur = max(0.2, item["duration"] - anim_dur)
        # resumable: reuse already-finished segments from an interrupted run
        if not (os.path.exists(anim_path) and abs(media_duration(anim_path) - anim_dur) < 0.25):
            encode_frames(frames, anim_path)
        if not (os.path.exists(hold_path) and abs(media_duration(hold_path) - hold_dur) < 0.30):
            encode_hold(still_path, hold_dur, hold_path)
        parts.extend([anim_path, hold_path])
        prev = final
        if i % 10 == 0 or i == n-1:
            log(f"  rendered slide {i+1}/{n}  ({s['title'][:48]})")
    return parts

def build_audio(chunk_indices, out_wav, gap=1.2, targets=None, total=None):
    """Concatenate narration clips and pad each chunk to its slide-block duration.

    `targets` maps chunk -> seconds of video that chunk occupies. Padding each clip to
    its target keeps narration locked to the visuals at every chunk boundary, so the
    track length equals the video length and nothing drifts.

    (Earlier versions reused one shared silence source for every gap, which ffmpeg
    duplicated into the neighbouring speech and corrupted the track - each gap now
    gets its own source, and padding is done per chunk with apad.)
    """
    audio_dir = os.path.join(ROOT, "audio")
    cmd = [ffmpeg(), "-y", "-loglevel", "error"]
    filters, inputs, present = [], [], []
    for c in chunk_indices:
        p = os.path.join(audio_dir, f"seg_{c:03d}.mp3")
        if os.path.exists(p):
            idx = len(present)
            inputs += ["-i", p]
            present.append(c)
            chain = f"[{idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
            if targets and c in targets:
                t = float(targets[c])
                chain += f",apad=whole_dur={t:.3f},atrim=0:{t:.3f},asetpts=PTS-STARTPTS"
            else:
                chain += f",apad=pad_dur={gap}"
            filters.append(chain + f"[a{idx}]")
    n = len(present)
    if not n:
        raise RuntimeError("No audio clips found")
    seq = "".join(f"[a{i}]" for i in range(n))
    filters.append(f"{seq}concat=n={n}:v=0:a=1[cat]")
    tail = "loudnorm=I=-16:TP=-1.5:LRA=11"
    if total:
        tail += f",apad=whole_dur={float(total):.3f},atrim=0:{float(total):.3f}"
    filters.append(f"[cat]{tail}[out]")
    cmd += inputs + ["-filter_complex", ";".join(filters), "-map", "[out]",
                     "-ar", "48000", "-ac", "2", out_wav]
    subprocess.run(cmd, check=True)

def chunk_targets(timeline):
    """Seconds of video each chunk occupies in the rendered timeline."""
    out = {}
    for item in timeline:
        out[item["chunk"]] = out.get(item["chunk"], 0.0) + item["duration"]
    return out

def remux_audio(video_in, video_out, timeline, log=print):
    """Replace the audio of an already-rendered video with a correctly built track."""
    chunks = sorted(chunk_targets(timeline))
    wav = os.path.join(os.path.dirname(video_out) or ".", "_narration_fixed.wav")
    log(f"  building narration for chunks {chunks[0]}..{chunks[-1]} ...")
    build_audio(chunks, wav, targets=chunk_targets(timeline),
                total=sum(i["duration"] for i in timeline))
    cmd = [ffmpeg(), "-y", "-loglevel", "error", "-i", video_in, "-i", wav,
           "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-movflags", "+faststart", "-shortest", video_out]
    subprocess.run(cmd, check=True)
    if os.path.exists(wav):
        os.remove(wav)
    log(f"  wrote {video_out}  ({media_duration(video_out)/60:.2f} min)")

def concat_video(parts, out_mp4, audio_wav=None, exact_duration=None):
    list_path = os.path.join(os.path.dirname(parts[0]), "concat.txt")
    with open(list_path, "w") as fp:
        for p in parts:
            fp.write(f"file '{os.path.abspath(p)}'\n")
    cmd = [ffmpeg(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", list_path]
    if audio_wav and os.path.exists(audio_wav):
        cmd += ["-i", audio_wav]
    cmd += ["-c:v", "copy", "-movflags", "+faststart"]
    if audio_wav and os.path.exists(audio_wav):
        cmd += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    if exact_duration:
        cmd += ["-t", f"{exact_duration:.3f}"]
    cmd += [out_mp4]
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-slides", type=int, default=None)
    ap.add_argument("--max-chunk", type=int, default=None)
    ap.add_argument("--out", default="preview_part1.mp4")
    ap.add_argument("--segments", default="render/part1")
    ap.add_argument("--remux-audio", action="store_true",
                    help="rebuild only the narration track and mux it onto the existing --out video")
    args = ap.parse_args()
    tl, total = build_timeline()
    if args.max_chunk is not None:
        tl = [i for i in tl if i["chunk"] <= args.max_chunk]
    print(f"Slides in scope: {len(tl)}   Estimated full runtime: {total/60:.2f} min")
    audio_chunks = [c for c in sorted(set(i["chunk"] for i in tl)) if os.path.exists(os.path.join(ROOT, "audio", f"seg_{c:03d}.mp3"))]
    print(f"Audio clips available: {len(audio_chunks)}  (chunks {min(audio_chunks)}..{max(audio_chunks)})")
    if args.remux_audio:
        src = os.path.join(ROOT, args.out)
        tmp = src + ".new.mp4"
        remux_audio(src, tmp, tl, log=lambda m: print(m, flush=True))
        os.replace(tmp, src)
        print("Re-muxed audio into", src, round(media_duration(src)/60, 2), "min")
        raise SystemExit(0)
    parts = render(tl, args.segments, max_slides=args.max_slides,
                   log=lambda m: print(m, flush=True))
    n = len(parts)//2
    vid_dur = sum(i["duration"] for i in tl[:n])
    wav = os.path.join(ROOT, args.segments, "narration.wav")
    build_audio(audio_chunks, wav, targets=chunk_targets(tl[:n]),
                total=sum(i["duration"] for i in tl[:n]))
    outp = os.path.join(ROOT, args.out)
    concat_video(parts, outp, wav if len(audio_chunks) else None, exact_duration=vid_dur)
    print("WROTE", outp, "duration", round(media_duration(outp)/60, 2), "min")
