"""
Measures narration clip durations (no ffprobe in this image — parses ffmpeg's stderr)
and writes 02-script/audio_manifest.json used by the scene timings.
"""
import json, os, re, subprocess, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AUDIO = os.path.join(ROOT, "01-assets", "audio", "narration")
MAN = os.path.join(ROOT, "02-script", "audio_manifest.json")


def dur(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path],
                         capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", out)
    if not m:
        return 0.0
    h, mi, s = int(m.group(1)), int(m.group(2)), float(m.group(3))
    return h * 3600 + mi * 60 + s


def main():
    clips, scenes = [], {}
    for f in sorted(glob.glob(os.path.join(AUDIO, "sc*.mp3"))):
        base = os.path.basename(f)
        sc = base[2:4]
        d = dur(f)
        clips.append({"file": os.path.relpath(f, ROOT), "scene": sc, "seconds": round(d, 2)})
        scenes.setdefault(sc, []).append(d)
    manifest = {
        "clips": clips,
        "scenes": {k: round(sum(v), 2) for k, v in sorted(scenes.items())},
        "narration_total_seconds": round(sum(c["seconds"] for c in clips), 2),
    }
    json.dump(manifest, open(MAN, "w"), indent=1)
    t = manifest["narration_total_seconds"]
    print(f"clips measured: {len(clips)}")
    for k, v in manifest["scenes"].items():
        print(f"  scene {k}: {v:7.1f}s")
    print(f"TOTAL NARRATION: {t/60:.1f} min ({t:.0f}s)")


if __name__ == "__main__":
    main()
