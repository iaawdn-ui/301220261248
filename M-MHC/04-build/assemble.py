"""
Final assembly — joins the fourteen scene renders into the delivered lecture.

This machine's static ffmpeg is a 2018 build: no `xfade`, and a single
filter-graph over fourteen 1080p inputs exhausts the 3 GB of RAM. So assembly
is done in segments:

    1. each scene is re-encoded once, as [0 .. dur-0.7]
    2. each junction is rendered as a 0.7 s clip where the incoming chapter
       slides over the outgoing tail
    3. segments + junctions are joined with the concat demuxer (stream copy)
    4. one audio mastering pass

All three transitions are pure translation — no scaling anywhere:

    Lateral Curtain  incoming chapter slides in from the right
    Depth Slide      incoming chapter slides up from below
    Corner Sweep     incoming chapter slides in diagonally from the lower right

Usage:
    python3 assemble.py                    # every scene in 05-output
    python3 assemble.py --demo 11 12 13    # smoke test a subset
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys

import theme as T

ORDER = [f"{i:02d}" for i in range(14)]
D = 0.70
BS = chr(92)
TMP = "/tmp/mhc_asm"

ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "19",
       "-pix_fmt", "yuv420p", "-r", "24", "-g", "48",
       "-video_track_timescale", "90000",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]

TRANSITIONS = [("Lateral Curtain", 0), ("Depth Slide", 1), ("Corner Sweep", 2)]


def duration_of(path: str) -> float:
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path],
                         capture_output=True, text=True).stderr
    for line in out.splitlines():
        if "Duration:" in line:
            h, m, s = line.split("Duration:")[1].split(",")[0].strip().split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    raise RuntimeError(f"no duration for {path}")


def run(cmd, quiet=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-1500:])
        raise SystemExit(f"failed: {' '.join(cmd[:6])} ...")


def make_segment(src, out, start, length):
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
           "-ss", f"{start:.3f}", "-t", f"{length:.3f}", "-i", src,
           "-map", "0:v:0", "-map", "0:a:0"] + ENC + [out]
    run(cmd)


def make_junction(a, b, out, a_dur, kind):
    """Incoming chapter slides over the outgoing chapter's final 0.7 s."""
    xexpr, yexpr = {
        0: (f"{T.W}*(1-t/{D})", "0"),
        1: ("0", f"{T.H}*(1-t/{D})"),
        2: (f"{T.W}*(1-t/{D})", f"{T.H}*(1-t/{D})"),
    }[kind]
    graph = (f"[0:v]fps=24,format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS[va];"
             f"[1:v]fps=24,format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS[vb];"
             f"[va][vb]overlay=x={xexpr}:y={yexpr}:eval=frame:eof_action=pass[v]")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
           "-ss", f"{a_dur - D:.3f}", "-t", f"{D:.3f}", "-i", a,
           "-ss", "0", "-t", f"{D:.3f}", "-i", b,
           "-filter_complex", graph, "-map", "[v]", "-map", "0:a:0",
           "-t", f"{D:.3f}"] + ENC + [out]
    run(cmd)


def master(concat_list, out):
    af = ("highpass=f=80,"
          "acompressor=threshold=-18dB:ratio=2:attack=12:release=260,"
          "equalizer=f=3000:t=q:w=1.0:g=0.4,"
          "loudnorm=I=-16:TP=-1.5:LRA=11")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
           "-f", "concat", "-safe", "0", "-i", concat_list,
           "-c:v", "copy", "-af", af,
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-movflags", "+faststart", out]
    run(cmd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", nargs="*", default=None)
    ap.add_argument("--out", default=os.path.join(
        T.OUTPUT, "Fundamentals-of-Mental-Health-Counseling_1080p.mp4"))
    args = ap.parse_args()

    scenes = args.demo if args.demo else ORDER
    paths = []
    for s in scenes:
        p = os.path.join(T.OUTPUT, f"sc{s}-scene.mp4")
        if not os.path.exists(p):
            print(f"missing: {p}")
            return 1
        paths.append(p)

    os.makedirs(TMP, exist_ok=True)
    durs = [duration_of(p) for p in paths]

    pieces = []
    for i, (p, d) in enumerate(zip(paths, durs)):
        tail = 0.0 if i == len(paths) - 1 else D
        seg = os.path.join(TMP, f"seg{i:02d}.mp4")
        print(f"segment {i:02d}: {d - tail:7.2f}s")
        make_segment(p, seg, 0.0, d - tail)
        pieces.append(seg)
        if tail:
            j = os.path.join(TMP, f"join{i:02d}.mp4")
            name, kind = TRANSITIONS[i % len(TRANSITIONS)]
            print(f"  junction {i:02d} -> {i + 1:02d}  [{name}]")
            make_junction(p, paths[i + 1], j, d, kind)
            pieces.append(j)

    lst = os.path.join(TMP, "concat.txt")
    with open(lst, "w") as fh:
        for p in pieces:
            fh.write(f"file '{p}'\n")

    total = sum(duration_of(p) for p in pieces)
    print(f"joining {len(pieces)} pieces -> {total / 60:.2f} min")
    master(lst, args.out)

    final = duration_of(args.out)
    print(f"wrote {args.out}  ({final / 60:.2f} min)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
