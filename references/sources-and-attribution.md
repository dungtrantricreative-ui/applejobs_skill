# Sources & attribution

Repo này không copy wholesale mã nguồn của repo bên ngoài. Nó **học các rule, số liệu và recipe ngắn** và ghi nguồn tại đây. `vendor/` giữ nguyên chính sách cũ: chỉ snapshot permissive đã pin version (xem `vendor/README.md`). Không bundle code GPL/AGPL/NOASSERTION.

## Nhóm 1 — 3D / WebGL / Shader / Blender

| Repo | Đã trích xuất vào |
|---|---|
| `iart-ai/webgl-animation-skills` | `deterministic-rendering.md` (seek harness, PRNG, dt clamp), `threejs-modern-patterns.md` (GLSL/curl/particles) |
| `cloudai-x/threejs-skills` | `threejs-modern-patterns.md` (r186 import map, Timer, shader chunks, postprocessing, RenderPipeline) |
| `scottstts/Threejs-Awesome-Graphics-Agent-Skills` | `visual-contract-and-validation.md` (VisualContract, isolation, measure, flicker, parity), `threejs-modern-patterns.md` (bloom/tone/fields/temporal) |
| `dgreenheck/webgpu-claude-skill` | `threejs-modern-patterns.md` (WebGPU/TSL compute, device loss), `deterministic-rendering.md` |
| `ahujasid/mcp-for-blender` | `blender-asset-pipeline.md` (bpy introspection, LOOK, PBR, Poly Haven, GLB export, safe mode) |
| `scenario-labs/blender-plugin` | `blender-asset-pipeline.md` (main-thread, capture_views, placement, tiling, rollback) |
| `zhuyansen/awesome-3d-skills` | benchmark/bảng lựa chọn tool; dùng để đánh giá optional vs bundle |

## Nhóm 2 — Motion / typography / explainer / editing

| Repo | Đã trích xuất vào |
|---|---|
| `iart-ai/motion-design-skills` | `art-direction-and-motion-spec.md`, `motion-presets.md`, `audio-and-captions.md`, `visual-contract-and-validation.md` |
| `iart-ai/kinetic-typography-skills` | stagger/reveal, font probe → `motion-presets.md`, `audio-and-captions.md` |
| `iart-ai/explainer-video-skills` | explainer/wrapped/diagram/whiteboard/isometric → `style-recipes.md`, `motion-presets.md` |
| `heygen-com/hyperframes` | spec/LOOK/story/review/motion/captions contract → hầu hết reference; runtime đã có sẵn trong `vendor/` |
| `remotion-dev/remotion`, `remotion-dev/skills` | `deterministic-rendering.md` (`useCurrentFrame`, stills), `motion-presets.md`, `audio-and-captions.md` |
| `motion-canvas/motion-canvas` | generator/tween/spring/time-event/random → `deterministic-rendering.md`, `motion-presets.md` |
| `myceldigital/remotion-claude-skill` | 4 spring presets (repo clone chỉ có 2 file; các `references/*.md` thiếu → lấy phần tương đương từ repo khác) |
| `haidrrrry/claude-remotion-skill` | theme/ease/spring, frame-check, logo sting, five-layer stack → `motion-presets.md`, `style-recipes.md` |
| `charlie947/motion-graphics-skills` | brand intake `brand.md`+`MOTION.md`, anti-slop, Vox/Reel specs → `art-direction-and-motion-spec.md`, `style-recipes.md` |
| `artemnovitckii/claude-animation-skills` | low-poly/voxel/cartoon/map/line-art/stick-figure/kurzgesagt specs → `style-recipes.md`, `audio-and-captions.md` (Kokoro) |
| `Tejashmakwana/motionmaxxing` | ease math, measured frame numbers, gates G0–G5, cinematic polish → `motion-presets.md`, `visual-contract-and-validation.md` |
| `nateherkai/herk-edit-kit` | per-project folders, transcript edit, captions, audio-reactive, B-roll, VERIFY evidence → `project-layout.md`, `audio-and-captions.md`, `style-recipes.md` |

## Nhóm 3 — Toán / khoa học

| Repo | Đã trích xuất vào |
|---|---|
| `iart-ai/manim-skills` | frame-first loop, 12 principles → `manim-mode.md`, `visual-contract-and-validation.md` |
| `Yusuke710/manim-skill` | narration→Kokoro→measured seconds→code→captions→timestamp feedback → `manim-mode.md` |
| `awesome-skills/manim-skill` | uv/Typst/checkhealth, video_inspection → `manim-mode.md` |
| `bassimeledath/manimate` | scene splitting, shared.py, retry≤3, Cairo, FFmpeg stitch → `manim-mode.md` |
| `ManimCommunity/manim` | source của API CE 0.22 (đối chiếu cú pháp) |
| `3b1b/manim` | ManimGL source (đối chiếu khác biệt, không trộn) |

## Tổng hợp

`zhuyansen/awesome-claude-video-skills` — taxonomy intent × renderer × input × artifact, benchmark 2.0–23.5 phút (video) và $0.46–$2.32 (3D), cảnh báo tool trả phí/chìa khóa/ToU. Dùng cho `SKILL.md` routing và `project-layout.md`.

## Chính sách tùy chọn

Không tự cài/gọi các tool sau khi chưa có xác nhận user: API trả phí/credit, DCC/engine proprietary (Unity/Unreal/Premiere/AE/CAD desktop), self-hosted GPU weights, hệ thống tool-surface lớn, repo UNKNOWN/UNSAFE. Dùng techniques tương đương tại chỗ (`seek(t)`, render local, CC0 sound, frame-anchored review) thay vì vendor tool.

Mọi snippet trong `references/` đã được viết lại/paraphrase có attribution. Nếu tái sử dụng runtime code of third party, giữ LICENSE/NOTICE tương ứng.
