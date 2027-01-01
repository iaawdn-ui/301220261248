# Fundamentals of Counseling Theories

**A full-length, narrated 1080p video lecture for the Master in Children and Adolescent Counseling**
**TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA**

---

## Watch the lecture

| Where | What you get |
|---|---|
| **This folder** — `Fundamentals_of_Counseling_Theories_1080p.mp4` | The complete lecture, **65:04, 1920×1080, 30 fps**, single file (82 MB — encoded to stay inside GitHub's 100 MB file limit) |
| **Google Drive → `M-CAC` → "Full Lecture (65 min, 1080p, single file) [corrected audio]"** | The same single-file master |
| **Google Drive → `M-CAC` → "Full Lecture Part A / Part B"** | The lecture in two halves (00:00–32:48 and 32:48–65:04), split exactly on a block pause so no sentence is cut, for slower connections |
| **This folder** — `Fundamentals_of_Counseling_Theories_Part1_1080p.mp4` | Opening-section preview, 11:46 |
| **This folder** — `CHAPTERS.md` | Chapter timestamps + all 80 slides with start times |
| **This folder** — `captions/` | English subtitles (`.srt` and `.vtt`, 906 cues) — load next to the video in VLC, QuickTime, Windows Media Player or a web player |
| **This folder** — `caption_preview_sample.mp4` | 30-second sample (02:00–02:30) with the captions burned in, so you can see exactly how they look before you load the sidecar file |
| **This folder** — `TRANSCRIPT.md` / `TRANSCRIPT.txt` | Full timestamped transcript — read the whole lecture, search it, or cite a passage by its timestamp |
| **This folder** — `SLIDES_Fundamentals_of_Counseling_Theories.pdf` | All 80 slides as a printable deck (13.33 × 7.5 in, widescreen) for revision, handouts and course records |
| **This folder** — `audio/seg_000.mp3` … `seg_052.mp3` | All 53 narration clips |

## What is inside

| File | Description |
|---|---|
| `LECTURE_SCRIPT.md` | Complete narration script — **8,525 spoken words**, 53 segments |
| `CHAPTERS.md` | Module chapter timestamps + full 80-slide index (jump straight to any topic) |
| `captions/` | Sidecar English captions — `Fundamentals_of_Counseling_Theories.en.srt` and `.vtt`, generated from the script by `src/make_captions.py` |
| `TRANSCRIPT.md` / `TRANSCRIPT.txt` | 8,525-word transcript in 15 module sections, 155 paragraphs, every paragraph stamped with its start time (Markdown and plain text) |
| `SLIDES_Fundamentals_of_Counseling_Theories.pdf` | 80-page slide deck exported from the master — every frame a settled slide with the footer credit, 10.5 MB |
| `PRODUCTION_PLAN.md` | Production blueprint and status log |
| `Fundamentals_of_Counseling_Theories_Part1_1080p.mp4` | Rendered narrated opening section (11.76 min, 1080p) |
| `assets/` | Hyper-photorealistic cover art + three section-opener illustrations |
| `src/slides.py` | 80-slide storyboard (modules 00–14), exact footer credit on every slide |
| `src/diagrams.py` | 32 animated concept diagrams (stroke draw-on, translation and opacity only) |
| `src/render.py` | 1080p/30 fps render engine (locked frame — no zoom) |
| `src/script_part1.py` … `script_part5.py` | Narration text, 52 chunks + intro tribute |
| `audio/` | 53 synthesized narration clips (single voice, loudness-normalised to −16 LUFS) |

## Curriculum — 14 modules, 80 slides

Timestamped chapter list: see [`CHAPTERS.md`](CHAPTERS.md).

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
- **Audio locked to the visuals.** Every narration segment is padded to the exact duration of its slide block,
  so all 53 segments start precisely with their slides (verified by cross-correlation, peak 1.000, 0.0 s drift)
  and the track ends with the video at 65:03. The ~11 s beat at the end of each block doubles as a note-taking pause.

## Technical specification

| Property | Value |
|---|---|
| Runtime | 65 min 04 s (requirement: 60 min +) |
| Resolution / frame rate | 1920 × 1080, 30 fps, H.264 High, yuv420p |
| Audio | AAC-LC, 48 kHz, stereo, 192 kb/s, −16 LUFS (loudnorm), no silence gap longer than 4 s |
| Container | MP4 with `+faststart` |
| Repo file size | 82 MB (H.264 CRF 28 + AAC 96 kb/s stereo) |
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
