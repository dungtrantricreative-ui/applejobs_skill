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

## Step 0: Pre-Flight Script Quality Gate (Mandatory)

Before writing storyboard JSON or video code, evaluate the user's visual description / shooting script against the matching guide (`references/cinematic-script-guide.md` for 3D, or `references/2d-motion-script-guide.md` for 2D/Motion Graphics):
1. **Check Pacing (3-Second Rule):** Does the script provide visual changes every `<= 3.0s`, or does it leave long 15–40s static/orbiting blocks?
2. **Check Medium Fit:**
   - For **3D**: Does it rely on live-action human facial acting (e.g., "raises eyebrow", "smirks") instead of 3D objects, camera grammar, lighting, and visual metaphors?
   - For **2D / Motion Graphics**: Does it dump static paragraphs on screen without staging ("one focal idea per beat"), stagger offsets, spring/easing physics, highlighter sweeps, or data/icon metaphors?
3. **Check Visual Specs:** Does it specify framing/layout, motion/easing, color palette, lighting/contrast, and transitions?

**If the user's visual description is weak, overly static, or poorly suited to 2D/3D motion:**
- **Tell the user candidly and directly** why the script will produce a boring or flat video.
- **Share the relevant rules from `references/cinematic-script-guide.md` or `references/2d-motion-script-guide.md`** along with **concrete rewrite proposals** (`<= 3.0s` micro-beats, visual metaphors, easing/staging, match cuts).
- **Ask the user to revise or approve the proposed shotlist** before proceeding to code generation (unless they explicitly instruct you to proceed immediately with your best judgment).

## Core Retention & Pacing Rules

1. **3-Second Visual Change Rule:** Never hold a static frame, unchanged 2D slide, or continuous unmotivated 3D orbit for more than **3.0 seconds**. Every `<= 3.0s` window must trigger at least one purposeful visual change (shot-size cut, layout shift, 3D exploded view, SVG draw/highlight sweep, geometric match cut, lighting shift, or staggered 1–4 word kinetic callout).
2. **Audio Sync & Clean Frame (No Default Subtitles):**
   - Use `srt_to_cues.py` to extract `cues.json` as the **beat-sync timeline** for motion and cuts.
   - Keep on-screen subtitles **OFF by default** (`showCaptions: false`) when voiceover audio is present, unless the user explicitly asks to burn subtitles into the video.
   - Render at **24 fps or 30 fps** with exact frame-index timing (`t = frameIndex / fps`). Avoid `ffmpeg concat -c:v copy` across low-FPS segments; render continuously or re-encode cleanly to prevent audio/video drift.

## Steps

1. Run **Step 0 (Pre-Flight Script Quality Gate)** on the user's brief/script.
2. If an SRT file is provided, parse it with `python3 scripts/srt_to_cues.py <subtitles.srt> cues.json` to extract exact cue timestamps and total video duration.
3. Plan the storyboard as JSON matching `references/scene-plan.schema.json`, breaking scenes into micro-shots (`<= 3.5s` each, or with explicit `beats` every `<= 3.0s`) aligned to `cues.json`, keeping each plan within `durationSeconds` (max 120s per plan; split into linked sub-compositions if longer).
4. Validate the storyboard before writing code by running `python3 scripts/validate_plan.py <plan.json>`.
5. If voiceover audio is provided, place it in `assets/` and wire `<audio src="./assets/..." data-start="0" data-duration="...">` inside the HyperFrames root composition.
6. Build deterministic visuals using `references/high-craft-threejs-patterns.md` (for 3D) and/or `references/2d-motion-patterns.md` (for 2D/Infographics).
7. Implement a single pure `poseAt(timeSeconds)` function wired to `hf-seek` that computes every 3D transform, 2D spring/easing curve, SVG `stroke-dashoffset`, chart value, and kinetic callout directly from `timeSeconds`.
8. Verify JavaScript syntax (`node --check`), check that all DOM selectors exist in `index.html`, and run `npx hyperframes check` plus `npx hyperframes snapshot` when Node, FFmpeg, and internet access are available (otherwise render via offline Chromium at 24–30fps or package the complete project as a `.zip` archive).

## Gotchas

- Never use `requestAnimationFrame`, `Date.now()`, `performance.now()`, `Math.random()`, or CSS `transition` / `@keyframes` timers inside a HyperFrames composition, because random-access frame seeking will break determinism.
- Always preload or procedurally generate all textures, fonts, and audio metadata before resolving `window.__hf.buildReady`.
- Keep `renderer.setPixelRatio(1)` and exact canvas dimensions (`1920x1080` or `1280x720`) so frame capture matches the composition container.
