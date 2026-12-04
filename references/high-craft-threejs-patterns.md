# High-Craft Three.js + HyperFrames Patterns

## 1. Deterministic Frame Contract

Every composition must expose `window.__hf.buildReady` and listen to `hf-seek`:

```js
addEventListener("hf-seek", (event) => {
  poseAt(Number(event.detail?.time ?? 0));
});
poseAt(0);
```

Never use `requestAnimationFrame`, `Date.now()`, `performance.now()`, or `Math.random()` in the composition. Use a deterministic seed/hash or a golden-angle distribution (`i * 2.399963229728653`) for procedural placement. Derive every transform, camera pose, light value and effect from absolute `timeSeconds`, never from the previous frame.

## 2. Build Scene Complexity from Relationships

Do not equate complexity with a pile of meshes. Before modeling, give each object/group a role: hero, causal prop, environment, scale cue, moving layer, or evidence/detail. Scale the count to the story. A hero product reveal might use a few precise objects; a process explainer may need many interacting parts, context props and simultaneous motion layers.

Build hierarchies (`THREE.Group`) for functional assemblies. Make parts interact: open, connect, transfer, deform, split, collide, reveal, align, duplicate or react to light/air/surface. Use meaningful parent/child transforms and staggered group timing so the shot communicates one readable causal event rather than many unrelated spins.

```js
function poseAssembly(t) {
  const reveal = easeOutCubic(clamp01((t - 1.2) / 0.9));
  core.position.y = mix(-0.8, 0, reveal);
  shell.rotation.y = mix(-0.5, 0.12, reveal);
  for (const part of parts) {
    const p = easeOutCubic(clamp01((t - part.delay) / part.duration));
    part.mesh.position.copy(part.closed).lerp(part.open, p);
    part.mesh.rotation.copy(part.closedRotation).slerp(part.openRotation, p);
  }
}
```

Keep a readable hierarchy. Secondary motion should be quieter than the action that carries the idea. Add particles, labels, bolts, cables, panels or debris only when they convey material, mechanism, scale or atmosphere.

## 3. Camera Choreography — No Default Orbit Loop

An orbit is one valid camera move, not the default. Use it when the viewer needs to inspect form or discover a new surface. Stop it once the reveal is complete. Do not drive `camera.position` around the hero with constant-angle sine/cosine for the whole video.

Author camera key poses by shot and interpolate position **and target** from absolute time. Choose among a locked composition, establishing wide, macro insert, top-down, low angle, dolly/push, lateral track, crane, foreground reveal, follow/lead, rack-focus effect, whip/match cut, or a motivated orbit. Do not use every move in every video.

```js
const cameraShots = [
  { from: 0, to: 2.4, pos: [4.8, 2.4, 7.5], target: [0, 0, 0], lens: 46 }, // establish
  { from: 2.4, to: 4.4, pos: [1.1, 0.9, 2.3], target: [0, 0.1, 0], lens: 78 }, // detail
  { from: 4.4, to: 6.8, pos: [-3.8, 4.2, 2.0], target: [0, 0, 0], lens: 35 }, // reveal layout
];
```

Blend position, target and focal length with deliberate easing; use a cut when the change in viewpoint should feel decisive. Include a reason for each movement in the shot plan: reveal, follow, emphasize scale, compare, reframe or establish geography. A stationary camera is a valid choice when object action carries the scene. Blender's camera reference explains focal length/field-of-view relationships; vary perspective for a reason, not for a generic “cinematic” label: [Blender Manual: Cameras](https://docs.blender.org/manual/en/latest/render/cameras.html).

## 4. Layer the Frame and Timeline

When the shot benefits from depth, stage foreground, midground and background with distinct roles. Use occlusion, parallax, atmospheric falloff and selective focus to separate planes. Do not force an out-of-focus foreground prop into every shot; a clean silhouette or graphic composition may be stronger.

Plan motion across independent tracks: object groups, camera, lighting/environment, materials, and typography/graphic overlays. Every <=3-second window needs a meaningful development in at least one track, not camera movement for its own sake. Alternate high-energy reveals with holds long enough to read shape and detail.

Possible event choreography: context -> anticipation -> mechanical action -> consequence -> detail insert -> larger reveal. This is one pattern, not a required template. A sequence may instead be one continuous take, stop-motion beats, a quiet material study, abstract transformation, montage or a deliberately static frame.

## 5. Studio Lighting and Surface Response

Avoid flat ambient-only scenes when form depends on specular shape. Use a combination of key, fill, rim, emissive or environment lighting only as appropriate to the chosen material and story. A procedural light-panel scene baked with `THREE.PMREMGenerator` can provide self-contained reflections for `MeshPhysicalMaterial`; it is an option, not a universal style.

## 6. Procedural Canvas Textures and Local Art Direction

Use `THREE.CanvasTexture` for authored roughness/color maps, labels, dials or small graphic detail when procedural generation improves the art direction. Keep all inputs deterministic and generated locally when possible. Choose surface response (roughness, metalness, clearcoat, transmission, normal detail) from material references rather than making every hero object chrome/glass.

## 7. Frame-Accurate Audio and Cue Sync

Place voiceover audio inside the HyperFrames root composition so FFmpeg muxes it automatically during render:

```html
<audio src="./assets/voice.mp3" data-start="0" data-duration="12" preload="auto"></audio>
```

Convert `.srt` files to `cues.json` using `scripts/srt_to_cues.py` for timing and semantic reference. Do not reproduce dialogue as on-screen subtitles unless explicitly requested; map selected ideas to object events, camera changes, holds or designed short callouts when useful. Do not turn every cue into a new camera move.
