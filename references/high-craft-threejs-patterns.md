# High-Craft Three.js + HyperFrames Patterns

## 1. Deterministic Frame Contract

Every composition must expose `window.__hf.buildReady` and listen to `hf-seek`:

```js
addEventListener("hf-seek", (event) => {
  poseAt(Number(event.detail?.time ?? 0));
});
poseAt(0);
```

Never use `requestAnimationFrame`, `Date.now()`, `performance.now()`, or `Math.random()`. Use golden-angle distribution (`i * 2.399963229728653`) for deterministic particle placement.

## 2. Studio Lighting via PMREMGenerator

Avoid flat ambient-only scenes. Build a procedural light-panel scene and bake it with `THREE.PMREMGenerator` into `scene.environment` so `MeshPhysicalMaterial` metals and glass show crisp specular highlights without external HDR files.

## 3. Procedural Canvas Textures

Generate `THREE.CanvasTexture` assets in memory for brushed-metal roughness maps, precision dials, and soft radial bokeh sprites so builds remain self-contained and fast.

## 4. 3-Second Micro-Beat Choreography

Never hold a single camera orbit for more than 3.0 seconds. Drive **micro-beats** (`beatIdx = Math.floor(t / 2.5)` or cue-aligned transitions) inside `poseAt(t)` to alternate between:
- **Wide establishing shot** -> **Crash zoom / detail close-up** -> **Low-angle hero**
- **Exploded view** (lifting watch crystal or separating parts along Z/Y)
- **Scale contrast** (e.g., placing a tiny 5k item next to a towering 6M hero prop)
- **Spotlight isolation** (dimming ambient/rim light on punchlines)

## 5. Voiceover Audio Sync (No Default On-Screen Subtitles)

Place voiceover audio inside the HyperFrames root composition so FFmpeg muxes it automatically during render:

```html
<audio src="./assets/voice.mp3" data-start="0" data-duration="12" preload="auto"></audio>
```

Convert `.srt` files to `cues.json` using `scripts/srt_to_cues.py`, then use `cues.json` inside `poseAt(t)` to trigger **visual beats and 1–4 word kinetic callouts** on each spoken line—keeping full-sentence subtitle bars hidden by default unless explicitly requested.
