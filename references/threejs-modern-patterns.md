# Three.js / WebGL / WebGPU hiện đại (r186+)

Kiểm tra version đã cài trước khi chọn API. Snapshot `vendor/threejs` trong repo này là **0.177.0**; các snippet dưới là cho r186+ và chỉ dùng khi project pin đúng version tương đương. Không trộn cú pháp cũ.

## Import & timer

```html
<script type="importmap">
{"imports":{
  "three": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.0/examples/jsm/"
}}
</script>
```

WebGPU cần **4 key** (`three`, `three/webgpu`, `three/tsl`, `three/addons/`) trỏ tới `three.webgpu.js` / `three.tsl.js`. Dùng `three/addons/...`, không `three/examples/jsm/...`. `Clock` bị deprecate từ r183: dùng `THREE.Timer()` + `renderer.setAnimationLoop()`. R3F: `state.clock.elapsedTime` (không `getElapsedTime()`), `dpr={[1,2]}`, `shadows="percentage"`, `frameloop="demand"` + `invalidate()`.

## Signal chain & tone mapping

```
scene pass → AO → atmosphere → HDR bloom → exposure/contrast
→ MỘT tone map → display grade → lens traits → output conversion
```

WebGL: `RenderPass → linear effects (bloom/DOF/SSAO) → SMAAPass → OutputPass → FXAA?`. Buffer `HalfFloatType`, samples 4. WebGPU: `pass() → node effects → một outputNode`, gọi `pipeline.render()` (không `renderer.render()`); `RenderPipeline` thay `PostProcessing` từ r183.

| Mapper | Dùng khi |
|---|---|
| `AgXToneMapping` | HDR/sunset, giữ hue highlight — mặc định hợp lý |
| `ACESFilmicToneMapping` | filmic contrast; coi chừng skin/gold |
| `NeutralToneMapping` | product/stylized/UI, ít hue shift |

Một tone-map owner: `outputColorTransform = true` **hoặc** `renderOutput(...)` đúng một lần, không cả hai. Tắt eye adaptation cho offline render. LUT 0–1 chỉ sau tone map. Không S-curve sau tone map quá mạnh (đo local contrast 8×8).

Bloom = veiling glare trên HDR signal **cao hơn white không phát sáng**. Threshold sau khi đã đặt exposure/emissive hierarchy (`spark > core > laser > lit surface`). Selective bloom đổi material phải `try/finally` và restore cả array. WebGPU `bloom()` trả **chỉ glow** → phải `.add(scenePassColor)`; `dof()/film()/rgbShift()/lut3D()/smaa()` trả ảnh hoàn chỉnh; `outline()/ssao()` trả mask.

## WebGPU / TSL

```js
import * as THREE from 'three/webgpu';
import { pass, renderOutput } from 'three/tsl';
import { bloom } from 'three/addons/tsl/display/BloomNode.js';
const renderer = new THREE.WebGPURenderer({ antialias: true });
await renderer.init();
const pipeline = new THREE.RenderPipeline(renderer);
const color = pass(scene, camera).getTextureNode('output');
pipeline.outputNode = color.add(bloom(color, 1.5, 0.4, 0.85));
pipeline.render();
```

`material.colorNode/roughnessNode/positionNode/emissiveNode/sizeNode`. Trong `If()` dùng `select()`, `.assign()`, `.toVar()`; JS reassignment không hoạt động. `computeAsync()/renderAsync()` deprecated. Device loss: `renderer.backend.device.lost.then(...)` (không await), recover bằng dispose + device mới. Canvas WebGPU transparent mặc định → đặt `scene.background`.

## Particles / fields

Semi-implicit Euler, drag, dt clamp, attractor softened `d2 = dx²+dy²+100`, curl noise divergence-free, grid spatial cho connected dots. GPU Points: `gl_PointSize = u_size*(10.0/-mv.z)`, `discard` ngoài circle, `AdditiveBlending + depthWrite:false`. Seed mọi randomness. Một field evaluation cho các kênh coupling; CPU/GPU parity tại fixed directions; phân tầng rồi jitter thay vì random thuần.

## Lỗi hay gặp

- Redeclare built-in uniform trong shader → compile error.
- `VideoTexture` cần `sRGBTransferEOTF(...)` trong ShaderMaterial.
- `RawShaderMaterial`: `glslVersion: THREE.GLSL3`, `precision highp float`, `in/out`, không redeclare matrix.
- TAA-only AA làm nhòe edge chuyển động → MSAA 4× trước, rồi specular AA/mip/aniso, TAA nhẹ.
- `clamp(uv,0,1)` trên screen-space lookup tạo streak ở edge → guard band + soft validity.
- `scene.remove()` không free GPU. R3F `useFrame` priority dương mà không tự render → Canvas đen.

Nguồn: cloudai-x/threejs-skills (fundamentals/shaders/postprocessing r186), iart-ai/webgl-animation-skills (shader-glsl/particle-system), scottstts graphics skills (bloom/exposure/temporal/fields), dgreenheck/webgpu-claude-skill (TSL/compute/device-loss).
