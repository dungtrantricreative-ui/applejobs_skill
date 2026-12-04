# AppleJobs 3D Scene Source

Project Three.js có thể chạy và render trực tiếp từ mã nguồn trong repo. Preview chỉ là hình ảnh 3D toàn khung: không có title/shot overlay, nhãn chương, phụ đề, thanh timeline hay controls.

Ví dụ dựng một cơ cấu cơ khí nhiều lớp, các nhóm con có vai trò khác nhau và một đoạn bung chi tiết. Camera có bốn kiểu tiếp cận với thời lượng không đều: wide reveal, macro insert, top-down/reframe và side settle. Vật liệu giấy, thép, đồng và đỏ gạch chỉ minh họa một art direction khác neon-tech.

Đây là study mẫu, không phải quota vật thể hay cấu trúc bắt buộc. Thay cơ cấu, mật độ chi tiết, vật liệu, nhịp và camera path theo câu chuyện. Tăng số lớp khi chúng làm rõ thông tin hoặc quan hệ, không phải để lấp đầy khung hình.

## Preview

Tại repo root:

```bash
npm --prefix examples install
npm --prefix examples run preview -- 3d-scene-source --host 127.0.0.1
```

Trang preview hiển thị frame đầu; không có scrubber hoặc nhãn giao diện. Render MP4:

```bash
npm --prefix examples run render -- --example=3d-scene-source --duration=12 --fps=30 --out=./examples/3d-scene-source/output.mp4
```

`renderAt(t)` tính trạng thái cảnh từ thời gian tuyệt đối, không phụ thuộc frame trước. Không dùng `requestAnimationFrame` hoặc orbit loop làm camera mặc định.
