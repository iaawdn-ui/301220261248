"""Renders SCENE 00 (title, ~27 s) with its narration — the motion proof."""
import os
import subprocess
import sys

import engine as E
import theme as T
import scene00

AUDIO = os.path.join(T.AUDIO, "sc00_01.mp3")
LEAD_IN = 0.9     # visual establishes before the voice arrives
TAIL = 1.6
OUT = os.path.join(T.OUTPUT, "00-proof-title.mp4")


def padded_audio(src, out, lead, tail):
    total = lead + E.media_duration(src) + tail
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src,
                    "-af", f"adelay={int(lead*1000)}|{int(lead*1000)},apad",
                    "-t", f"{total:.2f}",
                    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out], check=True)
    return total


def main():
    os.makedirs(T.OUTPUT, exist_ok=True)
    tmp = "/tmp/sc00_audio.wav"
    duration = padded_audio(AUDIO, tmp, LEAD_IN, TAIL)
    base_fn, tracks = scene00.build(duration)
    print(f"scene 00: {duration:.2f}s  ({int(duration*T.FPS)} frames)")
    E.render(base_fn, tracks, duration, OUT, audio=tmp,
             progress=lambda s, d: print(f"  {s:3d}s / {int(d)}s", flush=True))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
