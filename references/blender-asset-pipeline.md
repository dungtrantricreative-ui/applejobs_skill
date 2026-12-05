# Blender asset pipeline (tùy chọn)

Dùng khi cần asset `.glb` / PBR chất lượng cao cho scene Three.js. Blender/MCP là **external tool do user cung cấp**; không tự cài GPL addon vào skill repo. Chỉ copy rule + helper nhỏ do chính ta viết.

## Vòng lặp

`scene_summary → blockout real-scale → look(4 góc) → act → look lại → inspect → fix → export GLB → verify trong scene thật`.

- Blockout theo đơn vị mét: cửa 2.1m, bàn 0.75m, người 1.7m. Camera sớm: 35–50mm tự nhiên, 85mm+ product, 24mm interiors. HDRI 0.5–1.5 strength, key light trước, exposure sau.
- Mỗi `generate_3d` tạo **một hero object**, không cả scene; duplicate bằng `obj.copy()`. Không trộn low-poly với scan photoreal.
- Sau import: normalize theo world bbox — scale theo cạnh dài nhất tới kích thước mục tiêu, `z -= min_z` để đặt lên mặt đất, xoay hướng đúng, kiểm tra giao thoa bằng contact sheet 4 góc `front/right/top/three_quarter`.
- Provider trả nhiều variant: chọn **một primary mesh** theo thứ tự ưu tiên glTF > số PBR texture > số image > kích thước; các file còn lại giữ làm alternate, không import tất cả thành object riêng.

## bpy an toàn

```python
print(bpy.app.version)
[i.identifier for i in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
sock = bsdf.inputs.get("Emission Color") or bsdf.inputs.get("Emission")
```

- Introspect RNA thay vì đoán enum/socket. Tìm node theo `type`, không theo tên đã localization. `scene.render.engine` gán trong `try/except TypeError`.
- Data API hơn operator; nếu cần operator dùng `bpy.context.temp_override(area, region, active_object, selected_objects)`. Luôn quay lại OBJECT mode trong `finally`. Background mode không có `selected_objects/active_object`.
- Chỉ chạy bpy trên main thread của Blender; network work ở worker rồi queue kết quả.
- Mọi thứ capture/export thay đổi (render settings, active camera, frame, selection, overlays, engine) phải **restore trong `finally`**; xóa temp camera/image/camera data. Capture ghi vào `tempfile.TemporaryDirectory(prefix=...)` rồi xóa.

## PBR

- Một `ShaderNodeMapping` dùng chung cho mọi texture map. `channelspace`: chỉ albedo/base là `sRGB`; roughness/metallic/normal/height là `Non-Color`.
- Albedo→Base Color, roughness→Roughness, metallic→Metallic, smoothness→Invert→Roughness, normal→NormalMap, height→Bump distance 0.05. Không giá trị pure black/white: giữ ~0.02–0.9.
- Tiling thực: `Mapping Scale = surface_m / texture_m`, mặc định một repeat / 2m, box blend 0.1, tính cả object scale. Mesh không UV → `projection='BOX'`.
- Giá trị mẫu: painted wall base 0.5–0.7 / metal 0 / rough 0.8–0.9; polished metal 0.9/1/0.05–0.2; rubber 0.02–0.05/0/0.8; glass white/0/rough 0, transmission 1, IOR 1.45.
- Pack image vào `.blend` **trước** khi xóa thư mục download tạm. Ghi attribution (Poly Haven CC0 vẫn ghi tên/URL; Poly Pizza CC-BY phải credit) vào `assets/attribution.md` hoặc custom props.

## Export GLB

`bpy.ops.export_scene.gltf(filepath, export_format='GLB', use_selection=True, use_active_scene=True, export_apply=True, export_yup=True, export_animations=True, export_skins=True, export_morph=True, export_materials='EXPORT')` trong `temp_override(window, active_object, selected_objects, scene, view_layer)`, restore selection trong `finally`. Ghi vào `projects/<slug>/assets/models/<id>.glb` bằng atomic `.part` → `os.replace`. Sinh `previews/` 4 góc + `manifest.json` cạnh file.

## Bảo mật & dọn

- Agent Python chạy allowlist (bpy/bmesh/mathutils + stdlib thuần; chặn eval/exec/open/os/subprocess/socket/handler/timer/driver). Giữ MCP loopback-only; không log signed URL/credential. API key chỉ qua env.
- Download vào `mkdtemp`, chống zip-slip (path tuyệt đối phải nằm trong temp dir), xóa trong `finally`. Không trust filename/MIME — kiểm tra bytes.
- Output media hash-keyed + sidecar digest; LRU ~512MB; abandoned work >1 ngày xóa; child process offline `--factory-startup --disable-autoexec --background -noaudio`, kill sau 3s nếu không exit.

Nguồn: ahujasid/mcp-for-blender (guides, LOOK, Poly Haven import, export_scene, safe_mode), scenario-labs/blender-plugin (capture_views, placement, material_tiling, guarded rollback), zhuyansen/awesome-3d-skills (benchmark).
