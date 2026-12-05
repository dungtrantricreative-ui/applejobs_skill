# Deterministic frame rendering

Mọi output phải thỏa: cùng `t` + cùng seed + cùng manifest → cùng pixel, chạy bao nhiêu lần cũng vậy.

## Hợp đồng

```js
function poseAt(t) { /* pure: state = f(t), không mutate ngoài */ }
function renderAt(t) {
  poseAt(t);
  renderer.render(scene, camera);
}
const q = new URLSearchParams(location.search).get('t');
if (q !== null) {
  renderAt(parseFloat(q));
  window.__ready = true;          // một frame, không animation loop
} else {
  renderer.setAnimationLoop(() => renderAt(clock.getElapsedTime()));
}
```

- HyperFrames: một paused timeline duy nhất đăng ký `window.__timelines[id]`; bridge `hf-seek` → `renderAt(event.detail.time)`. Không `repeat:-1`; không tween `display/visibility` trên `.clip`; animate child.
- Remotion: `useCurrentFrame()` + `interpolate()` clamp cả hai đầu. `useVideoConfig().fps` cho mọi seconds→frames. CSS `transition`/`animation` không render được.
- Manim: timeline cố định trong `construct()`, `--seed` khi có randomness, không wall-clock.

## Cấm trong composition

`requestAnimationFrame` (ngoài harness preview), `Date.now()`, `performance.now()`, `Math.random()`, `setTimeout/setInterval`, `fetch` lúc render, Web Audio runtime, CSS `transition`/`@keyframes` timer. Thay bằng: seeded PRNG (mulberry32), `hash(index)` ổn định, giá trị derived từ index/t, fixed dt `Math.min(dt, 1/30)` (TSL/compute `0.1`), và state được pre-simulate thành array rồi lookup tại t.

## Shader / simulation

- GLSL là hàm thuần của `u_time`; `texture2D/varying/gl_FragColor` vẫn là alias được phép trong r186, nhưng đừng redeclare `position/normal/uv/modelViewMatrix/cameraPosition`.
- ShaderMaterial có `#include <tonemapping_fragment>` + `#include <colorspace_fragment>` khi tự output; trong composer để OutputPass làm việc đó.
- Curl noise divergence-free: `[ (N(x,y+e)-N(x,y-e))/2e, -(N(x+e,y)-N(x-e,y))/2e ]`; `smoothstep` GLSL với edge đảo ngược là undefined — viết `1 - smoothstep(-7,-1,y)`.
- GPU/CPU dùng **một** coordinate domain và một lần evaluate cho kênh liên quan; validate parity tại vài hướng cố định. Không đưa high-frequency dưới pixel vào field.
- TSL compute: `await renderer.init()` rồi `renderer.compute()` sync; trong `If()` dùng `.toVar()/.assign()/select()` — gán lại biến JS `value = value.add(1)` silently giữ node cũ. `hash(instanceIndex)` ổn định; `hash(instanceIndex + time*1000)` phá reproducibility.

## Asset & font

- Font local `assets/fonts/*.woff2` + `@font-face; font-display:block`; probe `fvar` thật trước khi animate variable font (rasterize "HAMBURGEFONSTIV" ở min/max, ink đen > light*1.2). Pin axis không dùng.
- Không fetch CDN lúc render. Texture/GLB/audio metadata preload xong mới resolve ready.
- `renderer.setPixelRatio(1)`, canvas đúng `1920×1080` hoặc `1280×720`; explicit resize policy; `preserveDrawingBuffer` khi chụp canvas.
- Giải phóng tài nguyên: `renderer.dispose()`, composer/RT `.dispose()`, R3F imperative `new THREE.X()` cần `useMemo` + cleanup; `scene.remove()` không giải phóng GPU.

## Kiểm tra nhanh

```bash
node --check src/app.js
python3 scripts/verify_video.py projects/<slug> --frames 0,1.5,3 --contact-sheet --probe
```

Chạy cùng `?t=1.5` hai lần và so sánh hash PNG. Nếu khác → còn wall-clock/random chưa bị triệt.

Nguồn: iart-ai/webgl-animation-skills (seek harness, seeded PRNG), cloudai-x/threejs-skills (r186 Timer/Clock, shader chunks), dgreenheck/webgpu-claude-skill (TSL compute), scottstts visual validation (fullQuality parity), kinetic-typography-skills (font probe), Remotion official skills.
