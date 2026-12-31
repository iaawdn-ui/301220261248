"""Build a timestamped transcript (Markdown + plain text) from the caption file.

The captions are already a verbatim, sentence-accurate rendering of the narration
with reliable timings, so the transcript is derived from them rather than from the
script: what a student reads is exactly what was spoken, including the way the
sentences were actually delivered.

Cues are grouped into readable paragraphs (>= 45 words, broken at a sentence end)
and each paragraph carries the timestamp where it begins. Sections follow the 14
module chapters in CHAPTERS.md.

Usage:
    python3 src/make_transcript.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRT = os.path.join(ROOT, "captions", "Fundamentals_of_Counseling_Theories.en.srt")
CHAPTERS = os.path.join(ROOT, "CHAPTERS.md")
MD_OUT = os.path.join(ROOT, "TRANSCRIPT.md")
TXT_OUT = os.path.join(ROOT, "TRANSCRIPT.txt")

TITLE = "Fundamentals of Counseling Theories"
PROGRAMME = "MASTER IN CHILDREN AND ADOLESCENT COUNSELING"
CREDIT = "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA"

PARA_WORDS = 45


def _clock(value):
    h, m, rest = value.split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def parse_srt(path):
    """Return [(start_seconds, end_seconds, text)] with the caption lines joined."""
    cues = []
    for block in open(path, encoding="utf-8").read().strip().split("\n\n"):
        lines = block.split("\n")
        if len(lines) < 3:
            continue
        start, end = [x.strip() for x in lines[1].split("-->")]
        text = " ".join(l.strip() for l in lines[2:]).strip()
        text = re.sub(r"\s+", " ", text)
        if text:
            cues.append((_clock(start), _clock(end), text))
    return cues


def parse_modules(path):
    """Return [(start_seconds, number, topic)] from the chapter table."""
    modules = []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*\*\*(\d{2}:\d{2})\*\*\s*\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", line)
        if not m:
            continue
        mm, ss = m.group(1).split(":")
        modules.append((int(mm) * 60 + int(ss), m.group(2), m.group(3).strip()))
    return sorted(modules)


def stamp(seconds, always_hours=False):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    if h or always_hours:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def paragraphs(cues):
    """Group cues into paragraphs that end on a sentence boundary."""
    out, cur, words = [], [], 0
    for seconds, _end, text in cues:
        if not cur:
            start = seconds
        cur.append(text)
        words += len(text.split())
        ends_sentence = text.rstrip()[-1:] in ".?!:"
        quote_end = text.rstrip().endswith(".'") or text.rstrip().endswith(".'\"")
        if (words >= PARA_WORDS and (ends_sentence or quote_end)) or words >= 100:
            out.append((start, " ".join(cur)))
            cur, words = [], 0
    if cur:
        out.append((start, " ".join(cur)))
    return out


def main():
    cues = parse_srt(SRT)
    modules = parse_modules(CHAPTERS)
    if not cues:
        raise SystemExit("no cues parsed from the SRT")
    total_words = sum(len(t.split()) for _, _, t in cues)
    runtime = cues[-1][1]

    # assign every cue to the module that contains it
    sections = []
    bounds = [m[0] for m in modules] + [float("inf")]
    for i, (start, number, topic) in enumerate(modules):
        lo, hi = bounds[i], bounds[i + 1]
        chunk = [(s, e, t) for s, e, t in cues if lo <= s < hi]
        if chunk:
            sections.append((start, number, topic, chunk))

    md = [f"# Transcript — {TITLE}", "",
          f"**{PROGRAMME}** · Triune Biblical University Global Extension, USA", "",
          f"{stamp(runtime, True)} of narration · {total_words:,} spoken words · "
          f"{len(cues)} caption cues · Modules 00–14", "",
          "Timestamps mark where each paragraph begins, so you can read along with the "
          "video or cite a passage. The text is the verbatim narration, produced from the "
          "same timings as the English subtitle track.", "",
          "---", ""]

    txt = [f"TRANSCRIPT — {TITLE}",
           f"{PROGRAMME}",
           CREDIT, "",
           f"Runtime {stamp(runtime, True)} · {total_words:,} spoken words", "",
           "=" * 72, ""]

    for start, number, topic, chunk in sections:
        head = f"Module {number} · {topic}"
        md += [f"## {head} — {stamp(start)}", ""]
        txt += [head.upper(), f"starts {stamp(start)}", ""]
        for p_start, text in paragraphs(chunk):
            md += [f"**[{stamp(p_start)}]** {text}", ""]
            txt += [f"[{stamp(p_start)}] {text}", ""]
        txt += ["-" * 72, ""]

    md += ["---", "", f"*{CREDIT}*", ""]
    txt += [CREDIT, ""]

    open(MD_OUT, "w", encoding="utf-8").write("\n".join(md))
    open(TXT_OUT, "w", encoding="utf-8").write("\n".join(txt))
    print(f"cues {len(cues)}  words {total_words}  modules {len(sections)}  "
          f"runtime {stamp(runtime, True)}")
    print("wrote", MD_OUT)
    print("wrote", TXT_OUT)


if __name__ == "__main__":
    main()
