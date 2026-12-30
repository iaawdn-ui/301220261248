# PRODUCTION PLAN
## "Fundamentals of Mental Health Counseling"
### A 60-Minute+ Full Video Lecture (1080p) for the Master in Mental Health Counseling Programme
**Produced for:** Triune Biblical University Global Extension, USA
**Author credit (locked footer):** TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA
**Format:** 1920 × 1080 · 24 fps master (30 fps deliverable) · H.264 High Profile · AAC 192 kbps stereo
**Target runtime:** 62–66 minutes
**Narration:** ≥ 8,600 spoken words (requirement: minimum 7,500)
**Tone:** Academic, professional, simple English, everyday examples. No faith-related content.

---

## 1. THE CREATIVE CONCEPT — "THE QUIET ROOM"

A mental health counseling lecture can easily look like a wall of bullet points. The concept here is
the opposite: the viewer sits inside a **calm, well-lit, premium lecture space** — a place that feels
like a private study in a school of psychology. The video behaves like a world-class conference
keynote: confident, clean, unhurried, and visually expensive.

Three rules drive every frame:

1. **Calm authority.** Motion is slow, deliberate and confident. Nothing bounces, nothing shakes,
   nothing flashes. The viewer should feel their shoulders drop.
2. **One idea per frame.** A slide never carries more than one anchor idea plus its supporting
   structure. The narration explains; the visual clarifies; they never compete.
3. **Cinematic depth without a camera.** Depth is created with layered panels, soft shadow,
   directional light and parallax **translation** — never with a scaling camera move.

> **Zoom policy (hard constraint):** this production contains **zero scale animation** — no Ken Burns,
> no dolly-in, no punch-in, no scale-based "pop". All reveal, motion and emphasis is achieved with
> translation, mask wipes, opacity ramps, line draws and light sweeps. This is enforced in code: the
> renderer's transform API exposes `translate`, `opacity`, `clip` and `rotate` only — a scale key is
> never passed to the compositor.

---

## 2. VISUAL IDENTITY

### 2.1 Palette — "Clinical Warmth"

| Role | Colour | Hex | Use |
|---|---|---|---|
| Deep base | Midnight Indigo | `#0B1430` | Background field, title cards |
| Base 2 | Oxford Navy | `#142A5C` | Panels, gradient stops |
| Primary accent | Teal Calm | `#00C2B2` | Headline rules, diagrams, progress |
| Secondary accent | Amber Warmth | `#FFB03B` | Numbers, highlights, call-outs |
| Tertiary accent | Coral Focus | `#FF6B6B` | Warnings, risk/crisis scenes |
| Support | Lavender Mist | `#8E9BFF` | Secondary diagram nodes |
| Paper | Soft Ivory | `#F4F7FB` | Body text, light scenes |
| Ink | Graphite | `#12182B` | Text on light panels |

Each scene uses **one dominant hue family** so the film reads as a colour-coded map of the syllabus
(indigo = foundations, teal = practice, amber = process, coral = risk/ethics, lavender = professional
growth). Colour therefore carries meaning, not decoration.

### 2.2 Typography

| Use | Typeface | Weight | Notes |
|---|---|---|---|
| Scene titles / section names | **Montserrat** | 700–800 | Uppercase, +8% tracking |
| On-screen body text, labels | **Inter** | 400–600 | Tight, highly legible |
| Pull-quotes, definitions | **Playfair Display** | 700 italic | Editorial contrast |

Type scale (1080p): scene title 88–104 px · subtitle 44 px · body 34–38 px · label 24 px ·
footer 20 px. Maximum 12 words per on-screen line, maximum 2 lines per block. Nothing smaller
than 20 px — this must be readable on a phone.

### 2.3 The Frame System

Every content frame carries a consistent, invisible grid: 120 px outer margin, 12-column structure,
safe-zone for the footer band. Three permanent elements:

- **Top-left chapter label** — thin teal bar + `MODULE 03 · THE HELPING PROCESS`
- **Progress rail** — a 4 px teal line along the very top edge, filling as the lecture advances
  (a quiet, continuous "you are here" cue used in premium conference decks)
- **Footer band** — dark 78 px translucent strip with, left: `FUNDAMENTALS OF MENTAL HEALTH COUNSELING`;
  centre-right: `TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA`; far right: scene number.

---

## 3. THE SIGNATURE ENTRANCE EFFECT — "THE TRIUNE REVEAL"

This is the presentation-style entrance used on every content scene. It is a **three-beat staged
reveal** — the reason it reads as premium is that each beat arrives 90–120 ms after the last, so the
eye is led rather than hit.

**Beat 1 — The Light Panel (0–450 ms).**
A large soft-edged panel wipes in from the left with a directional light sweep travelling across it
(mask wipe, `easeOutCubic`, 0.45 s). It sets the stage without announcing itself.

**Beat 2 — The Letterpress Rise (300–850 ms).**
The scene title is masked to a baseline: each word rises **from behind that baseline** into place,
staggered 70 ms apart, riding a `easeOutQuart` curve. It reads like type being set into the page —
a printing-press motion, not a slide-in. No scaling of any kind.

**Beat 3 — The Supporting Cascade (700–1400 ms).**
Support structure (cards, icon tiles, diagram nodes, bullet rows) arrives bottom-up in a 70 ms
cascade with a 6 px overshoot and settle — the smallest possible overshoot, so it feels "placed"
rather than "bouncy". Simultaneously, a 3 px teal accent rule **draws left to right** under the title
in 0.35 s, and the background parallax layer begins a slow 40 px drift.

**Exits** are always quieter than entrances: a single 220 ms opacity fall with a 20 px upward float.
Nothing darts off-screen.

### 3.1 Transition grammar between scenes

| Transition | Use | Description |
|---|---|---|
| **Lateral Curtain** | between major modules | old scene slides 18% left while fading; new scene enters from the right on a slightly slower curve — a "hand-off" feel |
| **Chapter Iris** | into a new module | soft radial mask opens from the chapter label, revealing the new scene |
| **Depth Slide** | within a scene (beat change) | panels translate vertically in opposite directions (layered depth) with no blur |
| **Light Dissolve** | into reflection/closing scenes | long 900 ms cross-dissolve with a diagonal light sweep |

All transitions are **translation + mask + opacity only**. Durations: 600–900 ms.

---

## 4. SCENE ARCHITECTURE (62–66 min)

| # | Scene | Runtime | Words | Visual treatment | Animation |
|---|---|---|---|---|---|
| 00 | **Cold open / title** | 0:50 | 120 | Hyper-photoreal cover art, slow light drift | Title Letterpress Rise; progress rail ignites |
| 01 | **Welcome & institutional dedication** | 3:20 | 420 | Prestige layout, honour plaque, portrait pedestal | Plaque assembly reveal; encomium lines cascade; crest rule draws |
| 02 | **What mental health counseling is — and is not** | 5:40 | 780 | Split-frame "is / is not" + wellness wheel | Wellness wheel segments rotate in as sectors; two-column contrast wipe |
| 03 | **Historical roots & professional identity** | 5:15 | 720 | Horizontal timeline, 6 milestones | Timeline scrubs left; milestone nodes pop-in via mask; year counters |
| 04 | **Theoretical orientations** | 6:15 | 900 | 2×2 orientation matrix | Quadrant cards fly into grid; CBT loop animated as a cycle |
| 05 | **The helping process: five stages** | 6:10 | 860 | 5-node horizontal process path | Path line draws left→right; nodes light sequentially; active node pulses |
| 06 | **The therapeutic alliance** | 4:20 | 620 | Three-way bond triangle | Three arcs draw to form the triangle; centre "trust" node ignites |
| 07 | **Core counseling skills** | 6:10 | 900 | Skill stack + live "dialogue" example cards | Stack layers slide-in; example exchange animates as chat beats |
| 08 | **Assessment & case formulation** | 5:15 | 760 | Biopsychosocial 3-ring formulator | Rings sweep in; case vignette builds piece by piece |
| 09 | **Ethics, law & multicultural competence** | 5:20 | 780 | Four-pillar ethics temple + competence compass | Pillars rise; compass needle swings; dilemma card flips |
| 10 | **Crisis, risk & safety planning** | 4:50 | 700 | Risk decision flow + safety net | Flowchart nodes connect with drawn arrows; safety net weave animation |
| 11 | **Supervision, growth & self-care** | 4:15 | 620 | Growth spiral + supervision triad | Spiral path draws; self-care wheel rotates through quadrants |
| 12 | **Synthesis: ten takeaways** | 3:00 | 420 | 10-tile recap grid | Tiles cascade 70 ms apart; final lock-up |
| 13 | **Close & credits** | 1:20 | 200 | Credential panel + author footer | Single Light Dissolve; footer credit holds 6 s |

**Total narration ≈ 8,600 words → ≈ 60–63 min of speech + deliberate breathing room = 62–66 min.**

### 4.1 Animated diagrams — nothing is left as a still
Every scene carries at least one *animated explainer*, not a static picture:

- **Wellness wheel** (Sc. 02) — eight sectors reveal in sequence, each with a one-line label; the
  wheel's hub breathes once per sector change.
- **History timeline** (Sc. 03) — a scrubbing rail with year counters that count up, and four
  contextual bands (moral treatment → guidance movement → professionalisation → evidence era).
- **CBT loop** (Sc. 04) — thought → feeling → behaviour cycle with a marker dot travelling the loop,
  used as the running example for the whole module.
- **Five-stage process path** (Sc. 05) — a line that draws itself, with the active stage gaining a
  soft halo (halo = opacity bloom, not a scale).
- **Alliance triangle** (Sc. 06) — three arcs drawing simultaneously to a closed triangle.
- **Skills stack** (Sc. 07) — layered cards with a worked micro-dialogue: client line, counsellor
  reflection, client response — three beats, each landing with a text rise.
- **Biopsychosocial rings** (Sc. 08) — biological / psychological / social rings interlocking, with
  vignette facts dropping into each ring.
- **Ethics pillars** (Sc. 09) — four pillars rising to support a lintel labelled "Public Trust";
  a dilemma card flips to show both sides.
- **Risk flowchart** (Sc. 10) — decision nodes with drawn connectors and a converging safety-plan node.
- **Growth spiral** (Sc. 11) — a spiral path drawing outward from "trainee" to "mastery".

---

## 5. NARRATION & SCRIPT DISCIPLINE

- **Simple English.** Everyday register, short sentences (avg. 14–18 words). No jargon without an
  immediate plain-language gloss.
- **Everyday examples, systematically.** One running cast of characters threads the whole lecture —
  *Ada* (a 34-year-old teacher with work-related anxiety), *Mr. Bello* (a 58-year-old widower with
  low mood), *Chidi* (a 19-year-old student facing panic in exams), and *Ngozi* (a school counsellor
  in training). The viewer meets the same people in every module, so abstract ideas always have a
  face attached.
- **Structure inside each module:** *Why it matters → What it is → How it works → Worked example →
  Common mistakes → Key takeaway.* A predictable rhythm is what makes 60 minutes feel like 20.
- **No faith-related content.** Academic and professional register throughout.
- **Delivery rate** ≈ 140–150 words per minute, with deliberate 1.5–2.5 s pauses at module seams.

Voice: a warm, authoritative, mid-paced narrator (auditioned and locked before recording).

---

## 6. AUDIO DESIGN

- Narration is the only spoken layer; music is optional and, if used, sits at −26 LUFS under voice
  (documentary-bed level) with no melody that competes with speech.
- Loudness target: **−16 LUFS integrated**, true peak ≤ −1.5 dBTP.
- Micro-fades on every scene seam (30 ms) to remove any click.
- Silence is used as a design element before each module's key takeaway.

---

## 7. PRODUCTION PIPELINE (reproducible, code-driven)

```
02-script/         narration script (word-counted, timecoded per scene)
01-assets/fonts    Montserrat / Inter / Playfair Display (OFL, converted to TTF)
01-assets/images   generated hyper-photoreal art (cover, module backdrops, portraits of place)
01-assets/audio    narration clips, measured with ffprobe
03-slides          rendered slide plates (PNG, 1920×1080)
04-build/          Python renderer: layout engine + motion engine + ffmpeg encoder
05-output          final master MP4
```

**Renderer design.** Every scene is declared as data (layout + motion timeline). The engine
pre-renders each element once into an RGBA layer, then per frame performs *only* bbox-limited
compositing with translated positions and alpha ramps — which is why a 60-minute 1080p master can be
produced on modest hardware. Frames are piped straight into ffmpeg (rawvideo → libx264) so no
intermediate frame files are written.

**Quality gates before final render:** storyboard stills of all 14 scenes approved → one 20-second
motion sample (the Triune Reveal + one diagram) approved → full render → loudness + frame-accuracy
QA → delivery.

---

## 8. DELIVERABLES

1. `05-output/Fundamentals-of-Mental-Health-Counseling_1080p.mp4` — 62–66 min master, 1080p, AAC stereo.
2. `01-assets/images/00-cover.png` — hyper-photoreal lecture cover (1920×1080, also exported 1280×720).
3. `02-script/narration-script.md` — full timecoded script (≥ 8,600 words).
4. `03-slides/` — every slide plate as PNG, reusable as a course deck.
5. `04-build/` — the generator, so any module can be re-cut or re-voiced later.

---

## 9. WORK ORDER

| Stage | Work | Output |
|---|---|---|
| 1 | Lock visual identity, palette, type, frame system | design tokens |
| 2 | Generate hyper-photoreal cover + module backdrops | `01-assets/images` |
| 3 | Write and word-count the full script (14 scenes) | `02-script` |
| 4 | Audition and lock narration voice | voice id |
| 5 | Record narration in scene-sized blocks, measure durations | `01-assets/audio` |
| 6 | Build the motion engine + Triune Reveal | `04-build` |
| 7 | Render 20-second motion proof for approval | sample MP4 |
| 8 | Render all 14 scenes, assemble, mix, master | 1080p master |
| 9 | QA: loudness, footer credit, no-zoom audit, runtime, word count | sign-off |
