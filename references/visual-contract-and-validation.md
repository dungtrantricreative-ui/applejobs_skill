# Visual contract & frame-anchored validation

"Render thành công" không phải bằng chứng chất lượng. Một frame chỉ là bằng chứng nếu nó tái tạo được và được soi ở đúng resolution.

## VisualContract (viết trước khi tune)

Ghi vào `art-direction.md` hoặc `review/visual-contract.json`:

```json
{
  "subject": "...",
  "identity": ["..."],
  "silhouette": ["..."],
  "materialSeparation": ["..."],
  "motion": ["..."],
  "cameraEnvelope": {"near": "...", "design": "...", "far": "..."},
  "lightingEnvelope": ["..."],
  "invariants": ["primary rim visible without bloom", "no mesh boundary at horizon"],
  "allowedDivergences": ["..."],
  "frameBudgetMs": 33,
  "seed": 1234
}
```

Mỗi invariant phải **quan sát được**. "Looks cinematic" không phải invariant. Kèm manifest trước mỗi render: seed, camera matrix/bookmark, viewport, DPR, thời gian `t`, quality tier, backend, version engine/asset. So sánh bằng đúng matrix, không "xoay cho giống".

## Trình tự validate

1. Freeze input deterministic (xem `deterministic-rendering.md`).
2. Render start / mid / end bằng **đúng props và asset sẽ giao**. Capture console `pageerror` + GLSL compile error → hard fail. Yêu cầu `window.__ready=true`.
3. Tạo contact sheet một lần, **mở và nhìn**. Không chấm điểm 0–10; viết ghi chú `t=4.2s · vị trí · vấn đề → đổi · giữ lại`.
4. Per-layer isolation khi có lỗi: albedo only → clay single-sided (chỉ sun) → clay + sky + GI → pre-grade (sau đúng một tone map) → từng term (AO/reflection/fog/bloom). Ánh xạ gap → layer sở hữu; raycast pixel trước khi sửa material/ánh sáng.
5. Đo (khi có ảnh reference): luma percentiles p1/p5/p25/p50/p75/p95/p99 (p1 = black veil), local contrast 8×8 (phát hiện "mean khớp nhưng flat"), mean sRGB, HSV saturation, clipped fraction (kênh ≥250), glow ring tại 10/25/50/90/140px, stripe coherence (`>max(0.3, 3/rows)` + amplitude >0.5 = barcode).
6. Temporal cho video: flicker sweep dịch camera ~0.3px (A vs B; pixel flip sắc ở edge = z-fighting), frame-stepped motion bisection 6 bước, fullQuality parity (`false` sau 30 frame vs `true` sau 1 frame phải khớp mean/color/silhouette <1%), guard band 15–20%, shadow/reflection cập nhật mỗi frame.
7. Encode rồi probe file thật: WxH, fps, codec, duration, color primaries/transfer/space. "Renders lie; the file doesn't."

## Checklist frame

- Frame 0 có nội dung, không black/logo/title card trang trí.
- Mỗi hold sample một frame; mỗi cut sample **hai bên**; whiteboard sample **giữa nét vẽ** (nib phải dính đầu nét).
- Chữ: không clip glyph, không FOUC, không banding,floor size đúng, số trên màn hình đúng với data.
- Loop: `frame(0)` và `frame(period)` pixel-identical; đo seam thay vì tin vào mắt.
- 3D: không floating/clipping asset, không inverted face, silhouette đọc được khi tắt bloom, không glow veil che form.
- Màu: một tone-map owner, exposure đông cứng, eye-adaptation tắt cho offline render.
- Audio: mọi hit có nguồn; caption hard-kill đúng; báo cáo đo được, không nghe.

## Ghi chú review

`review/` chứa: `sheet.png`, `frames/*.png`, `notes.md` (P0/P1/P2), `gates.json` (số đo được), `VERIFY.md` (lệnh, version, seed, frame đã nhìn, giới hạn chưa giải quyết). Chỉ sửa P0 và P1 đáng giá; re-snapshot **đúng range đã đổi**. Không tự nhận "verified" khi chưa mở ảnh.

Nguồn: scottstts Threejs-Awesome-Graphics-Agent-Skills (`threejs-visual-validation`, `graphics-validation-protocol.md`, `measure.py`), iart-ai motion-design-skills scripts (seek-shot/contact-sheet/probe-mp4), hyperframes `review.md`, claude-remotion-skill frame-check, motionmaxxing gates G0–G5, awesome-skills manim-skill `video_inspection.py`, herk-edit-kit `VERIFY.md`.
