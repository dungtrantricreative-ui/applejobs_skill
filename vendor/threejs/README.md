# Three.js snapshot

This is a curated local package snapshot from the official Three.js npm release **0.177.0** / Git tag **r177**, under the included MIT license.

## Included

- `build/three.core.js` and `build/three.module.js`: the browser ES-module runtime used by the local 3D example.
- `examples/jsm/controls/OrbitControls.js` and `TransformControls.js`: optional authoring/inspection controls. They are not render-time camera choreography and do not change the rule against default orbiting shots.
- `examples/jsm/environments/RoomEnvironment.js`: a procedural environment useful for local PMREM lighting setups.
- `examples/jsm/utils/BufferGeometryUtils.js`: geometry merge and utility functions.
- `examples/jsm/geometries/TextGeometry.js` and `examples/jsm/loaders/FontLoader.js`: 3D text support; font files are intentionally not bundled.
- `examples/jsm/loaders/GLTFLoader.js`: loading user-provided local glTF/GLB assets. No model assets or decoder packs are included.

The rest of the Three.js repository—unrelated builds, WebGPU/TSL builds, most add-ons, examples, tests, docs, fonts, and assets—is intentionally excluded to keep this repo small.

## Use

`examples/package.json` points `three` at this local folder (`file:../vendor/threejs`). Thus `import * as THREE from 'three'` and the listed addon paths resolve locally. New code should prefer the pinned APIs and included addons when offline; do not assume omitted addons or assets exist.

This snapshot removes the need to fetch Three.js itself. Vite and Playwright are still development dependencies, and rendering also needs Chromium and FFmpeg. Those tools are not vendored here.

## Provenance

Upstream: [mrdoob/three.js](https://github.com/mrdoob/three.js), tag `r177`, npm version `0.177.0`. See `LICENSE` for the MIT terms and copyright notice.
