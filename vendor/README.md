# Offline vendor snapshots

This directory contains deliberately small, version-pinned portions of two upstream projects so an AI or developer can inspect and reuse the code without fetching those repositories. The snapshots currently occupy about 3 MB, excluding Git metadata.

- [`threejs/`](./threejs/README.md): Three.js 0.177.0 / tag `r177`, MIT. Includes the local browser runtime and a short, selected addon set.
- [`hyperframes/`](./hyperframes/README.md): HyperFrames core runtime 0.10.11, Apache-2.0, plus the upstream Three.js/seek adapter sources and relevant docs.

Each subtree includes its upstream license. These are source snapshots, not a complete offline computer setup: the render examples still need Node, Vite, Playwright, Chromium and FFmpeg available locally. The local Three.js package itself does not require an npm download. The full HyperFrames CLI/engine is not bundled.

When updating either snapshot, update its local README/provenance and preserve upstream license files. Do not copy the entire upstream repository into this folder.
