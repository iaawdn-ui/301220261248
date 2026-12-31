"""Build sidecar captions (SRT + WebVTT) for the lecture from LECTURE_SCRIPT.md.

Timing model
------------
Every narration segment (000-052) is an independent audio clip. In the rendered
video each clip starts exactly when the first slide of its block appears (verified
by cross-correlation), so the clip's own start time is taken from the render
timeline and its spoken length is the clip's real duration. Inside a segment the
text is split into sentences and the clip's duration is shared out in proportion
to the number of words, which tracks speech closely enough for captions.

Cue quality rules
-----------------
* at most 12 words and 88 characters per cue (two lines of 42);
* a cue never ends on a function word such as "of", "the" or "and", so no cue
  dangles a preposition or article into the next one;
* breaks are preferred after punctuation, and lines are balanced rather than
  filled to the last character;
* neighbouring cues inside one sentence are merged when a cue would otherwise
  flash by (under 1.2 s or faster than 20 characters per second).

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

MAX_WORDS = 12
MAX_CHARS = 88
LINE_CHARS = 42
MIN_DUR = 1.2
MAX_CPS = 20.0

ABBREV = {"mr", "mrs", "ms", "dr", "prof", "st", "vs", "etc", "e.g", "i.e", "no", "fig"}

# Words a cue should not end on: articles, prepositions, conjunctions, auxiliaries.
WEAK = set("""
a an the of to in on at by for with from into onto over under about
and or but nor so than then that which who whom whose as if because while when where
is are was were be been being am do does did has have had having
will would shall should can could may might must
not no up out off down away back
""".split())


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


def bare(word):
    return word.lower().strip(".,!?;:\"'()")


def is_weak(word):
    return bare(word) in WEAK


def wrap(text, limit=LINE_CHARS):
    """Balance a caption over at most two lines instead of filling line one."""
    if len(text) <= limit:
        return text
    words = text.split()
    best = None
    for i in range(1, len(words)):
        first, second = " ".join(words[:i]), " ".join(words[i:])
        if len(first) <= limit and len(second) <= limit:
            score = abs(len(first) - len(second))
            if words[i - 1][-1] in ",;:!?":
                score -= 8                      # a clause boundary reads well
            if is_weak(words[i]):
                score += 6                      # do not start a line on "of"
            if best is None or score < best[0]:
                best = (score, first, second)
    if best:
        return best[1] + "\n" + best[2]
    half = (len(text) + 1) // 2
    cut = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - half))
    return " ".join(words[:cut]) + "\n" + " ".join(words[cut:])


def split_long(words, max_words=MAX_WORDS, max_chars=MAX_CHARS):
    """Greedily cut one sentence into captions that never dangle a function word."""
    cues, start, n = [], 0, len(words)
    while start < n:
        end, chars = start, 0
        while end < n:
            add = len(words[end]) + (1 if end > start else 0)
            if end > start and (end - start + 1 > max_words or chars + add > max_chars):
                break
            chars += add
            end += 1
        if end >= n:
            cues.append(" ".join(words[start:end]))
            break
        # Move the cut back so the cue ends on a content word, ideally after punctuation.
        cut = end
        for back in range(0, 4):
            cand = end - back
            if cand - start < 3:
                break
            last = words[cand - 1]
            if last[-1] in ",;:!?" or not is_weak(last):
                cut = cand
                break
        cues.append(" ".join(words[start:cut]))
        start = cut
    return cues


def joinable(a, b, max_words=MAX_WORDS, max_chars=MAX_CHARS):
    return (len(a.split()) + len(b.split()) <= max_words
            and len(a) + 1 + len(b) <= max_chars)


def smooth(cues, max_words=MAX_WORDS, max_chars=MAX_CHARS):
    """Merge cues that would read too fast with a neighbour in the same sentence."""
    out = list(cues)
    i = 0
    while i < len(out):
        dur = out[i][1] - out[i][0]
        fast = dur < MIN_DUR or (dur > 0 and len(out[i][2]) / dur > MAX_CPS)
        if fast and len(out) > 1:
            merged = False
            if i + 1 < len(out) and joinable(out[i][2], out[i + 1][2], max_words, max_chars):
                a, b = out[i], out[i + 1]
                out[i] = [a[0], b[1], a[2] + " " + b[2]]
                del out[i + 1]
                merged = True
            elif i > 0 and joinable(out[i - 1][2], out[i][2], max_words, max_chars):
                a, b = out[i - 1], out[i]
                out[i - 1] = [a[0], b[1], a[2] + " " + b[2]]
                del out[i]
                i -= 1
                merged = True
            if merged:
                continue
        i += 1
    return out


def place(weights, start, end):
    """Turn word weights into cue boundaries, then guarantee no cue flashes by for
    less than MIN_DUR: fast cues borrow time from the roomier neighbour, and the
    segment total is preserved so nothing drifts."""
    n = len(weights)
    wsum = sum(weights) or 1
    span = end - start
    b = [start]
    t = start
    for w in weights[:-1]:
        t += span * w / wsum
        b.append(t)
    b.append(end)
    for _ in range(200):
        moved = False
        for i in range(n):
            d = b[i + 1] - b[i]
            if d >= MIN_DUR - 1e-9:
                continue
            need = MIN_DUR - d
            prev_slack = (b[i] - b[i - 1]) - MIN_DUR if i > 0 else -1.0
            next_slack = (b[i + 2] - b[i + 1]) - MIN_DUR if i + 1 < n else -1.0
            if next_slack > 0 and next_slack >= prev_slack:
                b[i + 1] += min(need, next_slack)
                moved = True
            elif prev_slack > 0:
                b[i] -= min(need, prev_slack)
                moved = True
        if not moved:
            break
    return b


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
            pieces.extend(split_long(sent.split()))
        weights = [max(1, len(p.split())) for p in pieces]
        seg_end = start + spoken
        local = []
        cue_text = pieces
        # two passes: merge flashes first, then space what is left evenly enough
        for _ in range(2):
            b = place([max(1, len(p.split())) for p in cue_text], start, seg_end)
            local = [[b[i], b[i + 1], cue_text[i]] for i in range(len(cue_text))]
            merged = smooth(local)
            if len(merged) == len(local):
                break
            cue_text = [m[2] for m in merged]
        cues.extend(local)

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
