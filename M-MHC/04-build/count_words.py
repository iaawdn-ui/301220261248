"""
Parses 02-script/narration-script.md into scene narration blocks, reports the spoken
word count, and builds 02-script/tts_plan.json — a chunk plan where every chunk is
safely under the speech engine's 1,500-character limit.

Usage:
    python3 count_words.py            # word count + chunk plan
    python3 count_words.py --list N   # print chunks N..N+9 with their exact text
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPT = os.path.join(ROOT, "02-script", "narration-script.md")
PLAN = os.path.join(ROOT, "02-script", "tts_plan.json")

MAX_CHARS = 1440  # safety margin under the 1,500 engine limit


def parse(path):
    """Return [(scene_no, title, text)] from a markdown script with NARRATION sections."""
    scenes = []
    scene_no, title = None, None
    in_narration = False
    buf = []
    for raw in open(path, encoding="utf-8").read().splitlines():
        line = raw.rstrip()
        m = re.match(r"^## SCENE (\d+)\s*[—-]\s*(.+)$", line)
        if m:
            if scene_no is not None:
                scenes.append((scene_no, title, "\n\n".join(buf).strip()))
            scene_no, title = m.group(1), m.group(2).strip()
            buf, in_narration = [], False
            continue
        if re.match(r"^### NARRATION", line):
            in_narration = True
            continue
        if line.startswith("#") or line.startswith(">"):
            if not in_narration:
                continue
            in_narration = False
            continue
        if line.strip() == "---":
            in_narration = False
            continue
        if in_narration and line.strip():
            buf.append(line.strip())
    if scene_no is not None:
        scenes.append((scene_no, title, "\n\n".join(buf).strip()))
    return [s for s in scenes if s[2]]


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'])", text.replace("\n\n", " "))
    return [p.strip() for p in parts if p.strip()]


def chunk(text, limit=MAX_CHARS):
    out, cur = [], ""
    for s in split_sentences(text):
        if len(cur) + len(s) + 1 <= limit:
            cur = (cur + " " + s).strip()
        else:
            if cur:
                out.append(cur)
            if len(s) <= limit:
                cur = s
            else:  # pathological long sentence: split on commas
                pieces, c2 = re.split(r"(?<=,)\s+", s), ""
                for pc in pieces:
                    if len(c2) + len(pc) + 1 <= limit:
                        c2 = (c2 + " " + pc).strip()
                    else:
                        out.append(c2)
                        c2 = pc
                cur = c2
    if cur:
        out.append(cur)
    return out


def build():
    scenes = parse(SCRIPT)
    total_words = 0
    plan, idx = [], 0
    report = []
    for no, title, text in scenes:
        words = len(re.findall(r"[A-Za-z0-9']+", text))
        total_words += words
        chunks = chunk(text)
        report.append((no, title, words, len(chunks)))
        for c_i, c in enumerate(chunks, 1):
            idx += 1
            plan.append({
                "n": idx,
                "scene": no,
                "scene_title": title,
                "part": f"{c_i}/{len(chunks)}",
                "chars": len(c),
                "out": f"01-assets/audio/narration/sc{no}_{c_i:02d}.mp3",
                "text": c,
            })
    with open(PLAN, "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)

    print(f"{'SC':>3}  {'WORDS':>6}  {'CHUNKS':>6}  TITLE")
    for no, title, words, n in report:
        print(f"{no:>3}  {words:>6}  {n:>6}  {title[:58]}")
    print("-" * 78)
    print(f"TOTAL SPOKEN WORDS: {total_words}   CHUNKS: {len(plan)}")
    mins = total_words / 145
    print(f"ESTIMATED NARRATION RUNTIME: {int(mins)} min {int((mins % 1) * 60)} s  (at 145 wpm)")
    return total_words


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--list":
        start = int(sys.argv[2])
        plan = json.load(open(PLAN, encoding="utf-8"))
        for c in plan[start - 1:start + 9]:
            print(f"### CHUNK {c['n']}  scene {c['scene']}  part {c['part']}  "
                  f"{c['chars']} chars -> {c['out']}")
            print(c["text"])
            print()
    else:
        build()
