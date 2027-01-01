"""Export the 80 slides as a printable PDF deck.

One frame is taken from the finished master for every slide, a little after the
slide appears so entrance animations have settled. Nothing is re-rendered: the
PDF shows exactly the frames a student sees in the video, footer credit included.

Start times come from the slide index in CHAPTERS.md, which was written from the
same timeline the renderer used.

Usage:
    PYTHONPATH=.pylibs python3 src/make_slide_pdf.py
"""
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(ROOT, "Fundamentals_of_Counseling_Theories_1080p.mp4")
CHAPTERS = os.path.join(ROOT, "CHAPTERS.md")
OUT = os.path.join(ROOT, "SLIDES_Fundamentals_of_Counseling_Theories.pdf")

SETTLE = 1.5  # seconds after the slide starts, so entrances finish


def ffmpeg():
    from imageio_ffmpeg import get_ffmpeg_exe
    return get_ffmpeg_exe()


def slides():
    """Return [(number, seconds, title)] from the slide index table."""
    rows = []
    for line in open(CHAPTERS, encoding="utf-8"):
        m = re.match(r"\|\s*(\d{3})\s*\|\s*(\d{2}):(\d{2})\s*\|\s*\d+\s*\|", line)
        if m:
            rows.append((int(m.group(1)),
                         int(m.group(2)) * 60 + int(m.group(3)),
                         line.split("|")[5].strip()))
    return rows


def frame(seconds, path):
    subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error",
                    "-ss", f"{seconds:.2f}", "-i", MASTER,
                    "-frames:v", "1", "-q:v", "2", "-y", path],
                   check=True)
    return Image.open(path).convert("RGB")


def main():
    if not os.path.exists(MASTER):
        raise SystemExit("master video not found")
    rows = slides()
    if not rows:
        raise SystemExit("no slides parsed from CHAPTERS.md")

    pages = []
    with tempfile.TemporaryDirectory() as tmp:
        for number, seconds, title in rows:
            path = os.path.join(tmp, f"s{number:03d}.jpg")
            pages.append(frame(seconds + SETTLE, path))
            print(f"  slide {number:03d} at {seconds//60:02d}:{seconds%60:02d}  {title}")

    pages[0].save(OUT, save_all=True, append_images=pages[1:], resolution=144.0)
    size = os.path.getsize(OUT)
    print(f"slides: {len(pages)}  {pages[0].width}x{pages[0].height}  "
          f"{size/1e6:.1f} MB")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
