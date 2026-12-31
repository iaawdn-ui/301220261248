"""Renders SCENE 01 — institutional dedication (the encomium scene)."""
import importlib
import os
import sys

import engine as E
import theme as T
from scene_audio import build_scene_audio

SCENE = sys.argv[1] if len(sys.argv) > 1 else "01"


def main():
    audio, duration = build_scene_audio(SCENE)
    if not audio:
        print("no audio for scene", SCENE)
        return
    mod = importlib.import_module(f"scene{SCENE}")
    base_fn, tracks = mod.build(duration)
    out = os.path.join(T.OUTPUT, f"sc{SCENE}-scene.mp4")
    print(f"scene {SCENE}: {duration:.2f}s  ({int(duration*T.FPS)} frames)")
    E.render(base_fn, tracks, duration, out, audio=audio,
             progress=lambda s, d: print(f"  {s}s / {int(d)}s", flush=True))
    print("wrote", out)


if __name__ == "__main__":
    main()
