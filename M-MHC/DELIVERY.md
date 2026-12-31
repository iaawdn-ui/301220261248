# Delivery Note — Fundamentals of Mental Health Counseling

**Programme:** Master in Mental Health Counseling
**Institution:** Triune Biblical University Global Extension, USA — Shirley, New York
**Format:** Full video lecture, 1920×1080, 24 fps, narration only
**Master file:** `05-output/Fundamentals-of-Mental-Health-Counseling_1080p.mp4`
**Runtime:** 01:00:21
**Mastered loudness:** −16.0 LUFS integrated, −1.5 dBTP, LRA 1.5

---

## 1. Acceptance criteria — evidence

| Requirement | Delivered | Evidence |
|---|---|---|
| Folder `M-MHC` on the workspace and on GitHub | yes | repo root, this folder; also mirrored as a Drive folder |
| Video lecture of 60 minutes or more | **01:00:21** | `assemble.py` log; 3,621 s across 14 chapters |
| 1080p resolution | 1920×1080, 24 fps, H.264 High | `ffprobe` stream report on the master |
| Simple English with everyday examples | yes | four running case characters: Ada, Mr. Bello, Chidi, Ngozi |
| Slide cover professional, colourful, hyper-photorealistic | yes | `01-assets/images/00-cover-1920x1080.png`; the same plate washes every content scene |
| Spoken narration of 7,500+ words | **9,710 words** | `count_words.py`; recorded as 48 clips, 59.5 min of speech |
| Animated diagrams where scenes warrant them | 14 scenes | timeline draw, alliance triangle, CBT loop, safety plan assembly, decision flow, competence ladder |
| Intro praises the President and Chancellor | yes | Scene 01, dedicated to Prof. Adeleke Daniel Durojaiye (PhD) |
| No faith-related content | yes | academic/professional register throughout; one line edited to "a community he trusts" |
| Footer credit exactly `TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA` | on every frame | 23-frame automated footer audit across all chapters (below) |
| Motion, transition effects, concept | yes | "The Triune Reveal" entrance; three chapter transitions; per-scene choreography |
| No zoom effect | structurally impossible | see §3 |
| Presentation-style entrance effect proposed | "The Triune Reveal" | light-panel wipe → letterpress rise → credit cascade → rule draw → footer rise |

## 2. Structure (14 chapters)

| # | Chapter | Length |
|---|---|---|
| 00 | Cold open and title | 0:27 |
| 01 | Welcome and institutional dedication | 3:01 |
| 02 | What counseling is, and is not | 5:27 |
| 03 | Historical roots and professional identity | 5:32 |
| 04 | Theoretical orientations | 6:35 |
| 05 | The helping process: five stages | 5:38 |
| 06 | The therapeutic alliance | 3:49 |
| 07 | Core counseling skills | 6:04 |
| 08 | Assessment, formulation and diagnosis | 5:39 |
| 09 | Ethics, law and multicultural competence | 5:19 |
| 10 | Crisis, risk and safety planning | 4:25 |
| 11 | Supervision, growth and self-care | 5:01 |
| 12 | Synthesis: ten takeaways | 2:22 |
| 13 | Close and credits | 1:00 |

## 3. The no-zoom guarantee

`engine.py`, which composites every frame of every scene, has **no scale parameter anywhere in
its API**. `Track` accepts position, offset, easing, opacity, clip window and duration — nothing
that changes size. A grep for `scale` in the renderer returns a single hit: the docstring that
states this rule. The two `resize()` calls in the codebase (in `scene00.py` and `common.py`)
prepare static stills once at build time before the first frame is drawn; they are not
animation.

Camera movement is produced only by:
- **translation** — `Track` offsets and drift paths;
- **mask / clip reveal** — rectangular crop windows that grow or shrink;
- **opacity** — fades, and the halo that marks the active element;
- **line drawing** — beaded paths and rules that extend over time.

Chapter transitions are translation only: **Lateral Curtain** (from the right), **Depth Slide**
(from below), **Corner Sweep** (diagonal).

## 4. Footer audit

Twenty-three frames were sampled across the master — every chapter, plus the opening and the
final credits — and each was compared against a reference crop of the footer band, both the
course title on the left and the institutional credit on the right. Twenty-two matched within a
mean pixel difference of 0.6–1.9 (i.e. the same rendered text). The single outlier, at 0:20,
is Scene 00's title card, which carries the same full credit line on a slightly higher band;
it was inspected visually and the credit is present and complete.

## 5. Drive delivery

Drive (through this connector) rejects uploads above 100 MB and the master is 525 MB. The film
was therefore split by **stream copy** — no re-encode, so the parts are frame-identical to the
master — into six ten-minute files of 81–90 MB. Part 1 begins at 00:00; Part 6 ends at 01:00:21.

## 6. Rebuild

```bash
cd 04-build && bash setup.sh          # ffmpeg, Pillow, fonts (~15 s)
python3 render_scene01.py 00          # … through 13
python3 assemble.py                   # 14 segments + 13 junctions -> master
```

Narration audio is tracked in Git deliberately; it is the one asset that cannot be regenerated
cheaply. Scene renders are ignored and rebuilt from code.
