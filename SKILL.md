---
name: applejobs
description: Create deterministic, high-craft 3D and motion-graphics videos in code using HyperFrames and Three.js. Use when the user provides voiceover audio, SRT subtitles, or detailed scene descriptions to generate, architect, or upgrade code-based videos, 3D product reveals, keynote motion graphics, or JSON scene plans.
allowed-tools: execute_bash write_to_file view_file
---
# HyperFrames + Three.js Video Director

Build deterministic, high-retention, studio-grade HTML/Three.js 3D motion-graphics videos that sync tightly with voiceover audio and cue timestamps, and render identically frame-by-frame.

## When to Use

- The user provides voiceover audio, an SRT subtitle file, or detailed scene descriptions to build a video in code.
- The user wants a 3D product reveal, keynote motion graphics, or explainer video with deterministic rendering.
- The user wants to convert a brief into a validated JSON storyboard (`scene-plan.schema.json`) and compile it into a HyperFrames or WebGL2 project.

## Step 0: Pre-Flight Script Quality Gate (Mandatory)

Before writing storyboard JSON or 3D code, evaluate the user's visual description / shooting script against `references/cinematic-script-guide.md`:
1. **Check Pacing (3-Second Rule):** Does the script provide visual changes every `<= 3.0s` (or can it be broken into `<= 3.0s` micro-shots), or does it leave long 15–40s static/orbiting blocks?
2. **Check 3D Translatability:** Does it rely on live-action human facial acting (e.g., "raises eyebrow", "smirks", "sighs") instead of 3D objects, camera grammar, lighting, shadows, and visual metaphors?
3. **Check Cinematography Specs:** Does it specify shot sizes, camera angles, camera movement, lens feel, lighting/shadow, composition layers, and color mood?

**If the user's visual description is weak, overly static, or unfilmable in 3D:**
- **Tell the user candidly and directly** why the script will produce a boring or flat 3D video.
- **Share the core rules from `references/cinematic-script-guide.md`** along with **concrete rewrite proposals** (translating human acting into 3D metaphors, exploded views, match cuts, scale contrast, and `<= 3.0s` micro-shots).
- **Ask the user to revise or approve the proposed 3D shotlist** before proceeding to code generation (unless they explicitly instruct you to proceed immediately with your best judgment).

## Core Retention & Pacing Rules

1. **3-Second Visual Change Rule:** Never hold a static frame or continuous unmotivated orbit for more than **3.0 seconds**. Every `<= 3.0s` window must trigger at least one purposeful visual change (shot-size cut, angle shift, 3D exploded view, geometric match cut, lighting/spotlight shift, or 1–4 word kinetic callout).
2. **Audio Sync & Clean Frame (No Default Subtitles):**
   - Use `srt_to_cues.py` to extract `cues.json` as the **beat-sync timeline** for 3D motion and camera cuts.
   - Keep on-screen subtitles **OFF by default** (`showCaptions: false`) when voiceover audio is present, unless the user explicitly asks to burn subtitles into the video.
   - Render at **24 fps or 30 fps** with exact frame-index timing (`t = frameIndex / fps`). Avoid `ffmpeg concat -c:v copy` across low-FPS segments; render continuously or re-encode cleanly to prevent audio/video drift.

## Steps

1. Run **Step 0 (Pre-Flight Script Quality Gate)** on the user's brief/script.
2. If an SRT file is provided, parse it with `python3 scripts/srt_to_cues.py <subtitles.srt> cues.json` to extract exact cue timestamps and total video duration.
3. Plan the storyboard as JSON matching `references/scene-plan.schema.json`, breaking scenes into micro-shots (`<= 3.5s` each, or with explicit `beats` every `<= 3.0s`) aligned to `cues.json`, keeping each plan within `durationSeconds` (max 120s per plan; split into linked sub-compositions if longer).
4. Validate the storyboard before writing HTML or Three.js code by running `python3 scripts/validate_plan.py <plan.json>`.
5. If voiceover audio is provided, place it in `assets/` and wire `<audio src="./assets/..." data-start="0" data-duration="...">` inside the HyperFrames root composition.
6. Build studio-grade 3D visuals using `references/high-craft-threejs-patterns.md`: `THREE.PMREMGenerator` studio reflections, `MeshPhysicalMaterial`, procedural `CanvasTexture` maps, and custom GLSL backdrop shaders.
7. Implement a single pure `poseAt(timeSeconds)` function wired to `hf-seek` that computes every 3D transform, micro-beat camera cut, exploded view, shader uniform, and kinetic callout directly from `timeSeconds`.
8. Verify JavaScript syntax (`node --check`), check that all DOM selectors exist in `index.html`, and run `npx hyperframes check` plus `npx hyperframes snapshot` when Node, FFmpeg, and internet access are available (otherwise render via offline WebGL2/Chromium at 24–30fps or package the complete project as a `.zip` archive).

## Gotchas

- Never use `requestAnimationFrame`, `Date.now()`, `performance.now()`, or `Math.random()` inside a HyperFrames composition, because random-access frame seeking will break determinism.
- Always preload or procedurally generate all textures and audio metadata before resolving `window.__hf.buildReady`.
- Keep `renderer.setPixelRatio(1)` and exact canvas dimensions (`1920x1080` or `1280x720`) so frame capture matches the composition container.
