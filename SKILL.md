---
name: applejobs
description: Create deterministic, high-craft 3D, 2D motion-graphics, kinetic typography, and infographic videos in code using HyperFrames, Three.js, SVG, and HTML5 Canvas. Use when the user provides voiceover audio, SRT subtitles, or detailed scene descriptions to generate, architect, or upgrade code-based videos, 3D product reveals, 2D explainers, or JSON scene plans.
allowed-tools: execute_bash write_to_file view_file
---
# HyperFrames Video Director (3D + 2D Motion Graphics)

Build deterministic, high-retention, studio-grade **3D (Three.js)**, **2D Motion Graphics (SVG/HTML/Canvas2D)**, **Kinetic Typography**, and **Infographic** videos that sync tightly with voiceover audio and cue timestamps, and render identically frame-by-frame.

## Mode Selection

Determine the visual mode from the user's prompt (or ask if ambiguous):
- **`3d`**: Multi-object Three.js scenes, studio PMREM lighting, PBR materials, exploded views -> follow `references/high-craft-threejs-patterns.md` and `references/cinematic-script-guide.md`.
- **`2d-motion` / `infographic`**: Kinetic typography, Vox-style explainers, SVG path tracing, animated charts, UI/code demos, 2.5D parallax -> follow `references/2d-motion-patterns.md` and `references/2d-motion-script-guide.md`.
- **`mixed`**: 3D hero scenes combined with 2D kinetic typography, animated charts, or UI callouts.

Use the local source examples under `examples/` as starting code, not as external links to fetch. When writing Three.js or HyperFrames code, inspect the pinned local vendor snapshot under `vendor/` first; it contains the browser Three.js runtime, selected addons, the HyperFrames runtime, and relevant source/docs for offline reference. Respect the exact subset and version recorded in each vendor README; do not assume omitted addons, CLI packages, or assets are present. Copy/adapt the source into the user's project and keep all required project code/assets local unless the user explicitly approves an external asset source. Do not copy the example's visual style as a universal preset.

## Step 0: Pre-Flight Script Quality Gate (Mandatory)

Before writing storyboard JSON or video code, evaluate the user's visual description / shooting script against `references/cinematic-scene-writing-playbook.md` and the matching guide (`references/cinematic-script-guide.md` for 3D, or `references/2d-motion-script-guide.md` for 2D/Motion Graphics):
1. **Check Pacing:** Treat roughly 3 seconds as a diagnostic prompt, not a cut/animation quota. Are long static/orbiting sections intentionally composed and still serving the story, or do they lose attention without adding information? Do not reject a deliberate hold, one-shot or slow reveal just because it exceeds a fixed duration.
2. **Check Medium Fit:**
   - For **3D**: Does it rely on live-action human facial acting (e.g., "raises eyebrow", "smirks") instead of 3D objects, camera grammar, lighting, and visual metaphors?
   - For **2D / Motion Graphics**: Does it dump static paragraphs on screen without staging ("one focal idea per beat"), stagger offsets, spring/easing physics, highlighter sweeps, or data/icon metaphors?
3. **Check Visual Specs:** Does each shot specify the intended subject/action, shot size, camera angle and position, composition hierarchy, lens/perspective when useful, lighting source/direction/quality, shadow/contrast, movement and transition? Use the playbook as a decision guide, not a mandatory checklist of techniques.
4. **Create an Art-Direction Card:** State the visual thesis, genre/material language, palette with reasons, typography roles, a brief-specific motif, motion language and clichés to avoid unless justified. For an open brief, propose 2–3 genuinely distinct directions instead of defaulting to purple/neon gradients, glow, floating glass UI or a familiar “tech” preset. See `references/design-quality-guide.md`.
5. **For 3D, audit scene and camera choreography:** Explain the role of object groups and how they interact over time. Use more objects where they add mechanism, setting, scale or cause/effect; never impose an arbitrary object count. Assign a reason to each camera move. Do not use a continuous orbit as a substitute for shot design. Read `references/3d-scene-choreography.md`.

**If the user's visual description is weak, overly static, or poorly suited to 2D/3D motion:**
- **Tell the user candidly and directly** why the script will produce a boring or flat video.
- **Share the relevant rules from `references/cinematic-scene-writing-playbook.md` and the matching 3D or 2D guide** along with **concrete rewrite proposals** (story-led beats, visual metaphors, framing, light/shadow, easing/staging, match cuts), without forcing a fixed beat length.
- **Ask the user to revise or approve the proposed shotlist** before proceeding to code generation (unless they explicitly instruct you to proceed immediately with your best judgment).

## Core Retention & Pacing Rules

1. **Meaningful Progression:** Check for purposeful visual development roughly every **3.0 seconds** when the story needs it. This is a pacing diagnostic, not a mandate to cut, zoom, orbit or animate something at fixed intervals; deliberate holds and one-shot scenes are valid.
2. **Audio Sync & Clean Frame (No Dialogue-Subtitle Layer):**
   - Use `srt_to_cues.py` to extract `cues.json` as the **beat-sync timeline** for motion and cuts.
   - Never turn source SRT/voiceover dialogue into an on-screen subtitle layer by default. Treat SRT as timing/reference input only; add burned-in dialogue captions only when the user explicitly requests them. Designed titles, short labels, diagrams and kinetic callouts are separate visual elements, not transcript subtitles.
   - Render at **24 fps or 30 fps** with exact frame-index timing (`t = frameIndex / fps`). Avoid `ffmpeg concat -c:v copy` across low-FPS segments; render continuously or re-encode cleanly to prevent audio/video drift.

## Steps

1. Run **Step 0 (Pre-Flight Script Quality Gate)** on the user's brief/script.
2. If an SRT file is provided, parse it with `python3 scripts/srt_to_cues.py <subtitles.srt> cues.json` to extract exact cue timestamps and total video duration.
3. Plan the storyboard as JSON matching `references/scene-plan.schema.json`, aligning meaningful visual beats to `cues.json`. Write each scene with the decision logic in `references/cinematic-scene-writing-playbook.md`: what the image communicates, what changes, where the camera is, how the frame is composed, and how light/shadow support the idea. Choose shot and hold durations from the content; the roughly 3-second pacing diagnostic is not a mandatory cut/animation interval. Keep each plan within `durationSeconds` (max 120s per plan; split into linked sub-compositions if longer).
4. Validate the storyboard before writing code by running `python3 scripts/validate_plan.py <plan.json>`.
5. If voiceover audio is provided, place it in `assets/` and wire `<audio src="./assets/..." data-start="0" data-duration="...">` inside the HyperFrames root composition.
6. Build deterministic visuals using `references/high-craft-threejs-patterns.md` and `references/3d-scene-choreography.md` (for 3D), and/or `references/2d-motion-patterns.md` and `references/design-quality-guide.md` (for 2D/Infographics). Start from source in `examples/` and adapt it directly; do not make the user fetch an external starter.
7. Implement a single pure `poseAt(timeSeconds)` function that computes every 3D transform, 2D spring/easing curve, SVG `stroke-dashoffset`, chart value, and kinetic callout directly from `timeSeconds`. Keep the local renderer hook `window.renderAt(timeSeconds)`; when using HyperFrames, bridge the official `hf-seek` event's `event.detail.time` to that same function. Do not call a remote library from the composition.
8. Verify JavaScript syntax (`node --check`), check that all DOM selectors exist in `index.html`, then render with the local example runner where its dependencies are already installed. The vendored Three.js package needs no network download. Do not use `npx hyperframes` as an offline fallback: this repo includes the HyperFrames runtime and selected source/docs, not the full CLI/engine dependency tree. If the HyperFrames CLI is already installed, run its check/snapshot commands; otherwise use the local renderer at 24–30 fps or package the complete project as a `.zip` archive.

## Gotchas

- Never use `requestAnimationFrame`, `Date.now()`, `performance.now()`, `Math.random()`, or CSS `transition` / `@keyframes` timers inside a HyperFrames composition, because random-access frame seeking will break determinism.
- Always preload or procedurally generate all textures, fonts, and audio metadata before resolving `window.__hf.buildReady`.
- Keep `renderer.setPixelRatio(1)` and exact canvas dimensions (`1920x1080` or `1280x720`) so frame capture matches the composition container.
- **Share the relevant rules from `references/cinematic-script-guide.md` or `references/2d-motion-script-guide.md`** along with **concrete rewrite proposals** (story-led beats, visual metaphors, easing/staging, match cuts); do not force a fixed beat length.
6. **Keep the frame clean:** Treat the frame as the artwork, not a player or portfolio page. Do not add creator branding/watermarks, decorative title cards, chapter/shot numbers, page marks, progress bars, scrubbers or other interface chrome unless the brief explicitly needs them. Begin with the scene itself; retain only text that carries story or information.
