# Fundamentals of Counseling Theories

**A full-length, narrated 1080p video lecture for the Master in Children and Adolescent Counseling**
**TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA**

---

## Watch the lecture

| Delivery | Where |
|---|---|
| **Full master — 65:04, 1920×1080, 30 fps** | GitHub Release asset: [`m-cac-lecture-v1`](../../releases/tag/m-cac-lecture-v1) → `Fundamentals_of_Counseling_Theories_1080p.mp4` (183 MB) |
| **Streaming / download in three parts** | Google Drive folder `M-CAC` → *Full Lecture Part 1 of 3*, *2 of 3*, *3 of 3* (each under 100 MB) |
| **Opening section preview** | `Fundamentals_of_Counseling_Theories_Part1_1080p.mp4` in this folder (11.76 min, in-repo) |
| **Narration audio** | `audio/seg_000.mp3` … `audio/seg_052.mp3` (53 clips) |

> The single 65-minute master is 183 MB, which is above GitHub's 100 MB per-file limit for the repository tree,
> so it is attached to the Release (2 GB limit per asset) and mirrored to Google Drive. The in-repo preview,
> script, storyboard, source and all 53 narration clips are version-controlled normally.

## What is inside

| File | Description |
|---|---|
| `LECTURE_SCRIPT.md` | Complete narration script — **8,525 spoken words**, 53 segments |
| `PRODUCTION_PLAN.md` | Production blueprint and status log |
| `Fundamentals_of_Counseling_Theories_Part1_1080p.mp4` | Rendered narrated opening section (11.76 min, 1080p) |
| `assets/` | Hyper-photorealistic cover art + three section-opener illustrations |
| `src/slides.py` | 80-slide storyboard (modules 00–14), exact footer credit on every slide |
| `src/diagrams.py` | 32 animated concept diagrams (stroke draw-on, translation and opacity only) |
| `src/render.py` | 1080p/30 fps render engine (locked frame — no zoom) |
| `src/script_part1.py` … `script_part5.py` | Narration text, 52 chunks + intro tribute |
| `audio/` | 53 synthesized narration clips (single voice, loudness-normalised to −16 LUFS) |
| `deliver_parts/` *(not version-controlled)* | Three ~22-minute contiguous cuts of the master, each under 100 MB |

## Curriculum — 14 modules, 80 slides

00 Course orientation · 01 What a theory is · 02 History of the field · 03 Psychodynamic ·
04 Behavioural · 05 Cognitive & CBT · 06 Humanistic & person-centred · 07 Developmental ·
08 Vygotsky & Bronfenbrenner · 09 Family systems · 10 Solution-focused & narrative ·
11 Trauma-informed & strengths · 12 Integration & formulation · 13 Ethics & professional practice ·
14 Case study (Amara, age 13) and close.

## Design and production rules honoured

- **Simple English + everyday examples** on every concept slide.
- **No zoom, no scale, no Ken Burns, no push-in.** Every frame is a locked composition; motion comes from
  presentation-style entrances (wipe-reveal, staggered rise-and-fade, fly-in, cascade, stroke draw-on),
  translation-only ambient accents, and four slide-to-slide transitions (push, wipe, dissolve, split).
- **Animated diagrams** on 32 concept slides: iceberg of the mind, theory → approach → technique,
  classical conditioning, ABC model, CBT five-part model, Maslow's hierarchy, Erikson's ladder,
  Bronfenbrenner's nested rings, genogram, scaling ladder, trauma-informed principles and more.
- **Exact footer credit on every slide:** `TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA`.
- **Academic tribute to Prof. Adeleke Daniel Durojaiye (PhD)**, President and Chancellor,
  Triune Biblical University Global Extension, USA (Shirley, New York), appears **only in the intro scene**.
- **No faith-related content** — the lecture stays academic and professional throughout.

## Technical specification

| Property | Value |
|---|---|
| Runtime | 65 min 04 s (requirement: 60 min +) |
| Resolution / frame rate | 1920 × 1080, 30 fps, H.264 High, yuv420p |
| Audio | AAC-LC, 48 kHz, stereo, 192 kb/s, −16 LUFS (loudnorm), no silence gap longer than 4 s |
| Container | MP4 with `+faststart` |
| Spoken words | 8,525 (requirement: 7,500 +) |
| Colour system | Navy `#0F2544`, Teal `#0E8A8A`, Amber `#F2A93B`, Coral `#E86F51`, Cloud `#F7F9FC` |

## Rebuilding the master

```bash
pip install --target .pylibs pillow numpy imageio-ffmpeg
PYTHONPATH=$PWD/.pylibs python3 src/render.py \
    --segments render/full \
    --out Fundamentals_of_Counseling_Theories_1080p.mp4
```

The renderer is resumable: finished per-slide segments are reused if a run is interrupted.
