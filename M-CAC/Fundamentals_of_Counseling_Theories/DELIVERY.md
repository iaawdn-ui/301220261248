# Delivery Certificate — Fundamentals of Counseling Theories

**Programme:** Master in Children and Adolescent Counseling
**Institution credit (exact footer on every slide):** TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA
**Delivery date:** 31 December 2026
**Prepared for:** Prof. Adeleke Daniel Durojaiye (PhD), President and Chancellor, Triune Biblical University Global Extension, USA (Shirley, New York)

---

## 1. What is being delivered

| Deliverable | Format | Length | Size | SHA-256 |
|---|---|---|---|---|
| `Fundamentals_of_Counseling_Theories_1080p.mp4` — full lecture | MP4, H.264 + AAC | **65 min 04 s** | 82,020,435 B | `b8df5e1b7c9db93c5cbf936a13e94838b50503c34c41ae02a44f9f49309ff1e1` |
| `Fundamentals_of_Counseling_Theories_Part1_1080p.mp4` — opening section | MP4, H.264 + AAC | 11 min 46 s | 29,141,212 B | `646ccffb7320e3b25c97357a20c8ca0cc7887a2c0c4e77d1cb2076cc42c32881` |
| `LECTURE_SCRIPT.md` — full narration script | Markdown | 8,525 words / 53 segments | 54,798 B | `a658f030db954e5187aee36ae405732b5cfcbcccbf1f46848ccae0f5c55c9f33` |
| `CHAPTERS.md` — chapter map + 80-slide index | Markdown | 15 chapters | 8,968 B | `2702f2df6226e31f2f8d828a39cbb8571ff4307f3d8b9e4080e99348dae4e261` |
| `audio/seg_000.mp3 … seg_052.mp3` — narration masters | MP3, 64 kb/s | 53 clips | — | see `audio/` |
| `captions/…en.srt` / `…en.vtt` — English subtitles | SRT / WebVTT | 906 cues over 65:04 | 84,437 B / 81,024 B | `1486566227efc7b47c894f2ea0dccaf29ee52033409377e03e68ed3c82b3be07` (SRT) · `19c39dd9deb970cb87ce43ad5bbd5c974a527afb9f67b48750e8726ba6b6bd56` (VTT) |
| `caption_preview_sample.mp4` — 30 s sample with captions burned in | MP4 (H.264/AAC) | 00:30, 1920×1080 | 727,486 B | `9f989e059148e2008d68b51495346ba411fdef87b72d2c5a8fa1e52a2a8315c0` |
| `TRANSCRIPT.md` — timestamped transcript | Markdown | 8,525 words / 15 sections / 155 paragraphs | 56,252 B | `e3cfe26a745a65d84f9850df70777e7855b3caccad343b605c6f176850e8c564` |
| `TRANSCRIPT.txt` — same transcript, plain text | Text | 8,525 words | 56,550 B | `bcd90970ccc045011331aab14185f7666939fabd46747f0c55c257444e0a106f` |
| `SLIDES_Fundamentals_of_Counseling_Theories.pdf` — printable slide deck | PDF | 80 pages, 13.33 × 7.5 in (1920×1080 frames) | 10,485,679 B | `05ba0b797e833ca8d7869ce6a9b40d2beea1b925cb9fe70c7abd2c0997f7cc8c` |
| `assets/` — hyper-photorealistic cover + 3 section openers | PNG / JPG | — | — | see `assets/` |
| `src/` — storyboard (80 slides), 32 diagrams, renderer | Python | — | — | see `src/` |

Verify any file with:

```bash
sha256sum -c <<'EOF'
b8df5e1b7c9db93c5cbf936a13e94838b50503c34c41ae02a44f9f49309ff1e1  Fundamentals_of_Counseling_Theories_1080p.mp4
646ccffb7320e3b25c97357a20c8ca0cc7887a2c0c4e77d1cb2076cc42c32881  Fundamentals_of_Counseling_Theories_Part1_1080p.mp4
EOF
```

## 2. Technical specification

| Property | Value |
|---|---|
| Runtime | 65 min 03.49 s of both video and audio (requirement: 60 min +) |
| Picture | 1920 × 1080, 30 fps, H.264 High, yuv420p, locked frame |
| Sound | AAC-LC 48 kHz stereo, −16 LUFS (loudnorm), 53 narration segments |
| Spoken word count | 8,525 (requirement: 7,500 +) |
| Slides | 80 across 14 modules, exact footer credit on every slide |
| Animated diagrams | 32 (stroke draw-on, translation and opacity only) |
| Motion | Presentation entrances (wipe-reveal, staggered rise-and-fade, fly-in, cascade, stroke draw-on) + push / wipe / dissolve / split transitions |
| Zoom / scale / Ken Burns | **none** — verified by frame differencing inside holds |

## 3. Content compliance

| Requirement | Status |
|---|---|
| Simple English, everyday examples | ✅ an everyday example on every concept slide |
| Animated diagrams where warranted | ✅ 32 diagrams across the modules |
| Academic tribute to Prof. Adeleke Daniel Durojaiye (PhD) | ✅ intro scene only (slide 001, segment 000) |
| Faith-related content avoided | ✅ scan of script + slides returns only the university's own name/credit |
| Footer credit, every slide | ✅ `TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA` |
| 60 minutes + | ✅ 65:04 |
| 1,080p | ✅ 1920 × 1080 |

## 4. Quality assurance performed

| Test | Method | Result |
|---|---|---|
| File integrity | full decode of all 65 minutes (`ffmpeg -xerror -f null`) | no corrupt frames |
| Narration placement | cross-correlation of all 53 source clips against the final track | every segment starts at its slides, peak 0.999–1.000, 0.0 s drift |
| Track length | audio stream duration vs video stream duration | 65:03.49 = 65:03.49 |
| Dead air | silence detection, −40 dB, ≥ 4 s | 53 planned study pauses, ~11 s average, at block ends only |
| Loudness | volumedetect across the timeline | −18.7 to −19.1 dB mean throughout, peaks ≈ −1.5 dB |
| No zoom | frame differencing inside a static hold | mean difference 0.0, no scale change |
| Visual layout | all 80 slides rendered and inspected as contact sheets | label clearance, card/panel sizing, diagram contrast all corrected |
| Faith-content scan | regex scan of script, slides and chapter map | no faith-related teaching content |
| Captions | generated from the script with the real segment starts; every cue ≤ 12 words / ≤ 88 characters / 2 lines, no cue ends on a function word, no cue on screen under 1.2 s | 906 cues, 0 overlaps, mean 3.59 s per cue, mean 15.8 characters/s, first cue 00:00.000, last ends 64:52.99 |
| Transcript | derived from the caption cues, so the words are exactly what was narrated | 8,525 words, 155 paragraphs, word-for-word identical to `LECTURE_SCRIPT.md`, same 4,000 Hz sync anchors as the video |
| Slide deck | one frame per slide taken from the finished master 1.5 s after the slide appears, so entrances have settled | 80 pages, footer credit `TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA` on all 80, no re-render and no re-encode of the video |

## 5. Where the files live

1. **GitHub** — `main` branch, folder `M-CAC/Fundamentals_of_Counseling_Theories/`
   `https://github.com/iaawdn-ui/301220261248/tree/main/M-CAC/Fundamentals_of_Counseling_Theories`
2. **Google Drive** — folder `M-CAC`
   `https://drive.google.com/drive/folders/1xxG9WMzV6G9LY4Lm5QBttL5tOCrvugtB`
   contains the single-file master, the opening-section preview, a two-part split for slow links,
   the chapter map, script, production plan, README, cover art and the five narration-clip bundles.
3. **Workspace** — `M-CAC/Fundamentals_of_Counseling_Theories/` (same content as the repository).

## 6. Chapter map (full detail in `CHAPTERS.md`)

| Start | Module |
|---|---|
| 00:00 | Opening scene, orientation, academic tribute |
| 00:58 | Foundations — what a counselling theory is |
| 04:32 | History — the six great lineages |
| 08:15 | Psychodynamic approaches |
| 15:30 | Behavioural approaches |
| 21:47 | Cognitive approaches and CBT |
| 30:28 | Humanistic and person-centred |
| 37:17 | Developmental approaches |
| 40:54 | Family systems |
| 45:38 | Brief and narrative therapies |
| 49:15 | Expressive and play-based work |
| 50:44 | Trauma-informed and strengths-based practice |
| 54:38 | Integration and case formulation |
| 57:15 | Ethics and professional practice |
| 59:51 | Case study (Amara, 13) and close |

---

*Prepared and verified end-to-end by the production agent on 31 December 2026.*
