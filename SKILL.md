---
name: applejobs
description: Create deterministic, high-craft videos in code — Three.js/WebGL 3D, 2D motion graphics, kinetic typography, infographics, Manim math/science, Blender-authored 3D assets, and transcript/footage edits. Use when the user provides a brief, voiceover, SRT subtitles, reference video, data, or scene descriptions and wants a code-based video, a scene plan, project scaffolding, frame-anchored review, or an upgrade to an existing video project.
allowed-tools: execute_bash write_to_file view_file
---
# AppleJobs Video Director

Turn a brief into a **finished, verified video**, not just a plausible script. Every project is isolated under `projects/<slug>/`, every visible value is a pure function of time, and no video is delivered without a frame-anchored review loop.

## 1. Route first (artifact + mode)

Ask only when the answer changes the implementation. Default to the existing project's engine; do not silently migrate.

| Artifact / intent | Mode | Read next |
|---|---|---|
| Editable HTML/JS 3D scene, product reveal, exploded view | `3d` | `references/high-craft-threejs-patterns.md`, `references/threejs-modern-patterns.md`, `references/3d-scene-choreography.md`, `references/visual-contract-and-validation.md` |
| WebGPU / shader / particle / compute-heavy scene | `webgpu` | `references/threejs-modern-patterns.md`, `references/deterministic-rendering.md` |
| 2D explainer, infographic, kinetic type, chart, diagram | `2d-motion` / `infographic` | `references/2d-motion-patterns.md`, `references/2d-motion-script-guide.md`, `references/art-direction-and-motion-spec.md` |
| Math, physics, graphs, equations | `manim` | `references/manim-mode.md` (ManimCE only by default) |
| Reusable `.glb` / PBR asset authored in Blender | `blender-assets` | `references/blender-asset-pipeline.md` (optional external tool) |
| Existing footage cut by transcript, Reels/Shorts | `edit` | `references/audio-and-captions.md`, `references/style-recipes.md` |
| Named look (low-poly, voxel, 3D cartoon, map, line art, stick figure, Kurzgesagt-style flat vector) | any | `references/style-recipes.md` |
| Mixed 3D hero + 2D type/charts | `mixed` | combine the relevant rows |

The ~3-second rule is a **pacing diagnostic**, never a cut quota. Deliberate holds, one-shots and no-cut films are valid.

## 2. Isolate the project before writing anything

Run `python3 <skill-dir>/scripts/new_project.py <slug> --mode <mode> --root <workspace>` once (all script paths below are relative to the skill directory unless stated). Never put `index.html`, scene files or raw media at the workspace root. This creates `projects/<slug>/` with `project.json`, `BRIEF.md`, `art-direction.md`, `scene-plan.json`, `cues.json`, `src/`, `assets/{voice,music,sfx,models,textures,fonts,images}/`, `frames/`, `review/`, `renders/`, `cache/`, `attribution.md`, `VERIFY.md` and a local `.gitignore`. See `references/project-layout.md`.

- <slug>: lowercase kebab-case. The script refuses to overwrite an existing project.
- All voice, TTS metadata, 3D models, textures, fonts, reference media and generated intermediates stay inside that one folder. Deleting a project = deleting that folder; `python3 scripts/clean_project.py <slug> --cache-only` keeps sources but reclaims the big space.
- Copy/adapt code from `examples/` and the pinned `vendor/` snapshot into `projects/<slug>/src/`. Do not assume omitted addons, CLI packages or assets exist; do not fetch external assets without explicit approval. Record every external asset in `attribution.md`.

## 3. Pre-flight quality gate (mandatory, before plan or code)

1. Read `references/cinematic-scene-writing-playbook.md` plus the mode guide(s) above.
2. Check **medium fit**: 3D should use objects, camera grammar, light and metaphor — not live-action facial acting. 2D should stage one focal idea per beat — not static paragraphs.
3. Write an **art-direction card** using `references/art-direction-and-motion-spec.md`: visual thesis, material language, palette with reasons, typography roles, one motif, motion language, and a named ban list. State 2–3 genuinely distinct directions for an open brief; never default to purple/neon/glass/tech or to arbitrary objects + orbit.
4. Write a numeric **motion spec** from `references/motion-presets.md`: one easing family, base timing unit, stagger rhythm, two motion layers max, one hero per frame, hold discipline. If the brief supplies a brand, run brand intake into `art-direction.md` and treat it as the source of truth.
5. Apply the **anti-slop bans** in `references/art-direction-and-motion-spec.md`. Page chrome/HUD and invented proof have no exception. Other defaults are allowed only as a named, justified decision.
6. If the brief is weak or flat, say so directly, share the relevant rules with concrete rewrite proposals, and ask for approval before coding — unless the user said to proceed with best judgment.

## 4. Inputs and plan

1. SRT -> `python3 scripts/srt_to_cues.py <file.srt> projects/<slug>/cues.json`. SRT is a **timing input**; never burn dialogue into subtitles unless explicitly requested.
2. Voice/TTS -> `assets/voice/`, with measured line durations in `assets/voice/lines.json`. Music/SFX -> their own folders; see `references/audio-and-captions.md`.
3. Music -> `python3 scripts/beat_grid.py --bpm <BPM> --fps <FPS> --duration <SECONDS>` for cumulative-rounded beat frames; use the same array for cuts and captions.
4. Write `scene-plan.json` to `references/scene-plan.schema.json` and validate: `python3 scripts/validate_plan.py projects/<slug>/scene-plan.json`. Keep plans <=120s; split longer films into linked scenes.
5. For Manim, one `Scene` class per clip; for Blender, export one primary `.glb` into `assets/models/` with attribution before scene assembly.

## 5. Build deterministically

- One pure `poseAt(timeSeconds)` / `renderAt(timeSeconds)` (or `render(t)`, `useCurrentFrame()`) owns every transform, spring, SVG dashoffset, chart value and callout. Keep `window.renderAt(t)` and bridge HyperFrames `hf-seek` `event.detail.time` to it.
- Start from `templates/seek-harness.js` + the local examples. `?t=N` renders **one** frame, sets `window.__ready = true`, and does not run the animation loop. See `references/deterministic-rendering.md`.
- Banned inside a composition: `requestAnimationFrame`, `Date.now()`, `performance.now()`, `Math.random()`, `setTimeout`, runtime `fetch`, CSS `transition`/`@keyframes` timers. Use seeded PRNG, index-derived variation, fixed/clamped dt, preloaded local fonts/audio, and frozen exposure/adaptation.
- Three.js specifics: one tone-map owner; bloom only above non-emissive whites; correct composer order; `await renderer.init()` for WebGPU; `toVar()/select()/assign()` in TSL. See `references/threejs-modern-patterns.md`.
- Manim specifics: `from manim import *`, `python -m manim render`, `renderer=cairo`, raw `MathTex` with `{{ }}`, measured TTS durations driving `run_time`. See `references/manim-mode.md`.

## 6. Frame-anchored verification (hard gate)

"Render succeeded" is not approval. Run `python3 scripts/verify_video.py projects/<slug> --frames 0,mid,end --contact-sheet --probe` and **actually inspect** the sheet.

1. Seek/freeze start, middle, end, one frame inside every hold, both sides of each cut, and mid-stroke for draw-on animation. Same `t` must produce identical pixels on a second run.
2. Treat page errors, console errors and shader compile errors as hard failures; require a readiness flag.
3. Inspect for black/blank frame 0, clipped glyphs, font swap, banding, z-fighting, floating or clipping 3D assets, glow veil, flat 8x8 texture, drift at seams, loop mismatch, and wrong on-screen numbers. Fix P0 first, re-render only the changed range.
4. Probe the encoded file with `--probe`: WxH, fps, codec, duration, color metadata. Audio is **measured, not heard**; report that explicitly.
5. Record evidence in `review/` and fill `VERIFY.md`: commands, versions, seed, inspected frames, P0/P1 notes, unresolved limits. Never claim that a lint pass proves visual quality.
6. For 3D, add the checks in `references/visual-contract-and-validation.md`: VisualContract invariants, per-layer isolation, single-sided clay, ~0.3px flicker sweep, seed extremes, full-quality parity.

## 7. Deliver and clean

1. Final MP4 in `renders/`; keep the editable project in `src/`. Archive superseded renders into `renders/archives/` instead of overwriting.
2. Delete disposable QC frames and `cache/` only inside the project: `python3 scripts/clean_project.py <slug> --cache-only --dry-run` first, then without `--dry-run`. Never delete `.hyperframes/` history or raw source media.
3. Run `python3 scripts/check_project.py projects/<slug>` before delivery: manifest, referenced assets, attribution, plan validity, and disk usage.
4. Keep frame 0 meaningful, the frame clean (no watermark, chapter number, progress bar or player UI), and SRT dialogue unburned by default.

## Gotchas

- `srt_to_cues.py` gives timestamps, not captions. `showCaptions` defaults to `false`.
- Avoid `ffmpeg concat -c:v copy` across low-FPS segments; re-encode to prevent drift.
- Render at 24/30 fps with exact `frameIndex / fps`; `setPixelRatio(1)` and exact canvas dimensions.
- No external CDN at render time. Fonts, models, textures and audio must be local under `assets/`.
- Tools that need paid credits, API keys, GUI apps or >20min unattended runs are optional and require user confirmation; see `references/sources-and-attribution.md`.
