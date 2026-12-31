"""Builds one continuous, padded audio track per scene from its narration clips."""
import glob
import json
import os
import subprocess

import engine as E
import theme as T

WORK = "/tmp/mhc_audio"
LEAD = 0.9
TAIL = 2.2
# the closing chapter holds its credit plaque a little longer
TAIL_BY_SCENE = {"13": 13.5}


def scene_clips(scene):
    return sorted(glob.glob(os.path.join(T.AUDIO, f"sc{scene}_*.mp3")))


def build_scene_audio(scene, workdir=WORK):
    os.makedirs(workdir, exist_ok=True)
    clips = scene_clips(scene)
    out = os.path.join(workdir, f"sc{scene}.wav")
    if not clips:
        return None, 0.0
    # join narration clips into one bed
    bed = os.path.join(workdir, f"sc{scene}_bed.wav")
    lst = os.path.join(workdir, f"sc{scene}.txt")
    with open(lst, "w") as f:
        for c in clips:
            f.write(f"file '{c}'\n")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                    "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", "highpass=f=80,acompressor=threshold=-18dB:ratio=2:attack=12:release=220",
                    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", bed], check=True)
    total = LEAD + E.media_duration(bed) + TAIL_BY_SCENE.get(scene, TAIL)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", bed,
                    "-af", f"adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad",
                    "-t", f"{total:.2f}", "-ar", "48000", "-ac", "2",
                    "-c:a", "pcm_s16le", out], check=True)
    return out, total


if __name__ == "__main__":
    import sys
    sc = sys.argv[1] if len(sys.argv) > 1 else "01"
    p, t = build_scene_audio(sc)
    print(f"scene {sc}: {t:.2f}s -> {p}")
