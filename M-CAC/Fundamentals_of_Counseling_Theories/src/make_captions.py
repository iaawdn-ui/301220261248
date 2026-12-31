"""Build sidecar captions (SRT + WebVTT) for the lecture from LECTURE_SCRIPT.md.

Timing model
------------
Every narration segment (000-052) is an independent audio clip. In the rendered
video each clip starts exactly when the first slide of its block appears (verified
by cross-correlation), so the clip's own start time is taken from the render
timeline and its spoken length is the clip's real duration. Inside a segment the
text is split into sentences and the clip's duration is shared out in proportion
to the number of words, which tracks speech closely enough for captions.

Usage:
    PYTHONPATH=.pylibs python3 src/make_captions.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render  # noqa: E402  (timeline + ffmpeg helpers)

ROOT = render.ROOT
SCRIPT = os.path.join(ROOT, "LECTURE_SCRIPT.md")
OUT_DIR = os.path.join(ROOT, "captions")

ABBREV = {"mr", "mrs", "ms", "dr", "prof", "st", "vs", "etc", "e.g", "i.e", "no", "fig"}


def load_segments():
    """Return {index: text} for every '### Segment NNN (x words)' block."""
    text = open(SCRIPT, encoding="utf-8").read()
    segs = {}
    for m in re.finditer(r"^### Segment (\d{3})[^\n]*\n\n(.+?)(?=\n\n### Segment |\n\n---|\Z)",
                         text, re.S | re.M):
        segs[int(m.group(1))] = " ".join(m.group(2).split())
    if not segs:
        raise SystemExit("no segments parsed from LECTURE_SCRIPT.md")
    return segs


def split_sentences(paragraph):
    """Split into sentences, keeping initials (B. F. Skinner) and abbreviations intact."""
    parts, buf = [], ""
    tokens = re.split(r"(?<=[.!?])\s+", paragraph)
    for tok in tokens:
        if buf:
            last_word = re.split(r"[\s(]", buf.rstrip())[-1].lower().strip(".,!?;:'\"")
            prev_token = buf.rstrip().split()[-1] if buf.rstrip() else ""
            single_letter = len(prev_token.strip(".,;:!?\"'")) <= 2 and prev_token[:1].isupper()
            if last_word in ABBREV or single_letter:
                buf += " " + tok
                continue
        buf += (" " + tok) if buf else tok
        parts.append(buf)
        buf = ""
    if buf:
        parts.append(buf)
    return [p.strip() for p in parts if p.strip()]


def merge_short(sentences, min_words=6):
    """Glue very short sentences onto the following one so cues do not flicker."""
    out = []
    carry = ""
    for s in sentences:
        s = (carry + " " + s).strip() if carry else s
        carry = ""
        if len(s.split()) < min_words:
            carry = s
            continue
        out.append(s)
    if carry:
        if out:
            out[-1] = (out[-1] + " " + carry).strip()
        else:
            out.append(carry)
    return out


def ts(t, vtt=False):
    if t < 0:
        t = 0.0
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    if vtt:
        return f"{h:02d}:{m:02d}:{s:06.3f}"
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def wrap(text, limit=42):
    """Two-line caption wrapping at a word boundary."""
    if len(text) <= limit:
        return text
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > limit and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    if len(lines) > 2:  # keep at most two lines, merging the tail
        lines = [lines[0], " ".join(lines[1:])]
    return "\n".join(lines)



def pack_cues(text, max_words=12, max_chars=88):
    """Pack narration into caption-sized cues: <=12 words and <=88 characters,
    breaking after punctuation when the cue is at least 6 words long."""
    words = text.split()
    cues, cur, chars = [], [], 0
    for w in words:
        add = len(w) + (1 if cur else 0)
        if cur and (len(cur) >= max_words or chars + add > max_chars):
            cues.append(" ".join(cur))
            cur, chars = [w], len(w)
            continue
        cur.append(w)
        chars += add
        if len(cur) >= 6 and w[-1] in ",;:!?":
            cues.append(" ".join(cur))
            cur, chars = [], 0
    if cur:
        if cues and len(cur) < 4:
            cues[-1] = cues[-1] + " " + " ".join(cur)
        else:
            cues.append(" ".join(cur))
    return cues


def build():
    segs = load_segments()
    timeline, total = render.build_timeline()
    starts = {}
    for item in timeline:
        starts.setdefault(item["chunk"], item["start"])

    cues = []
    for idx in sorted(segs):
        start = starts.get(idx)
        if start is None:
            continue
        clip = os.path.join(ROOT, "audio", f"seg_{idx:03d}.mp3")
        spoken = render.media_duration(clip)
        if spoken <= 0:
            continue
        pieces = []
        for sent in merge_short(split_sentences(segs[idx])):
            pieces.extend(pack_cues(sent))
        weights = [max(1, len(p.split())) for p in pieces]
        wsum = sum(weights)
        t = start
        for s, w in zip(pieces, weights):
            dur = spoken * w / wsum
            cues.append([t, min(t + dur, start + spoken), s])
            t += dur
    # remove micro-gaps / overlaps introduced by rounding
    for i in range(len(cues) - 1):
        cues[i][1] = min(cues[i][1], cues[i + 1][0])
    cues[-1][1] = min(cues[-1][1], total)

    os.makedirs(OUT_DIR, exist_ok=True)
    srt_path = os.path.join(OUT_DIR, "Fundamentals_of_Counseling_Theories.en.srt")
    vtt_path = os.path.join(OUT_DIR, "Fundamentals_of_Counseling_Theories.en.vtt")

    with open(srt_path, "w", encoding="utf-8") as fp:
        for i, (a, b, text) in enumerate(cues, 1):
            fp.write(f"{i}\n{ts(a)} --> {ts(b)}\n{wrap(text)}\n\n")

    with open(vtt_path, "w", encoding="utf-8") as fp:
        fp.write("WEBVTT\n\nNOTE Fundamentals of Counseling Theories — "
                 "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA\n\n")
        for a, b, text in cues:
            fp.write(f"{ts(a, vtt=True)} --> {ts(b, vtt=True)}\n{wrap(text)}\n\n")

    print(f"segments: {len(segs)}  cues: {len(cues)}  runtime: {total/60:.2f} min")
    print("wrote", srt_path)
    print("wrote", vtt_path)
    return cues


if __name__ == "__main__":
    build()
