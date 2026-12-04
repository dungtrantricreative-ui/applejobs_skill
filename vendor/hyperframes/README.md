# HyperFrames snapshot

This folder keeps a small, version-pinned slice of the official HyperFrames project for local/offline reference and for compositions that need the official browser runtime.

## Included

- `runtime/hyperframe.runtime.iife.js`: production browser runtime from `@hyperframes/core` 0.10.11.
- `source/runtime/adapters/three.ts` and `seek-dispatch.ts`: readable upstream TypeScript source excerpts for Three.js readiness and the `hf-seek` event behavior. These are reference source files, not a standalone build; their imports/types live elsewhere in the upstream monorepo.
- `docs/runtimes.md` and `docs/3d.md`: upstream guidance for seekable runtimes and 3D compositions.
- `LICENSE`: the upstream Apache-2.0 license.

## Provenance

The runtime bundle and license are from the published [`@hyperframes/core` 0.10.11 package](https://www.npmjs.com/package/@hyperframes/core), built from the [HeyGen HyperFrames repository](https://github.com/heygen-com/hyperframes). The source excerpts and docs are from upstream commit `306c1823a15781daf363b7b62467dffa1e5213cb`.

## Scope and local precedence

This is not a full HyperFrames checkout. It omits the CLI, Studio/editor, renderer/producer packages, tests, registry, sample media, and the Node dependency tree. The runtime bundle is available locally, but installing/running the full HyperFrames CLI still requires its own preinstalled or cached toolchain and dependencies.

Use the upstream files here to check the real event contract and runtime behavior when the network is unavailable. For AppleJobs storytelling, visual design, scene density, camera direction, subtitle policy, and frame cleanliness, the root `SKILL.md` and `references/` take precedence over upstream defaults.
