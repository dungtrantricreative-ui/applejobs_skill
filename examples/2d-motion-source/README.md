# AppleJobs 2D Motion Source

Project Canvas 2D nằm trực tiếp trong repo. Preview chỉ hiển thị hình ảnh; không có nhãn thương hiệu, chương/shot, phụ đề, thanh scrub hay thanh timeline. Những chữ nằm bên trong tranh là nội dung đồ họa được chọn có chủ đích, không sao chép lời thoại/SRT.

## Source

- `index.html`: trang preview tối giản, chỉ có canvas 720 × 1280.
- `src/motion.js`: easing và spring thuần theo thời gian.
- `src/demo.js`: bốn cảnh Canvas 2D với khoảng thời gian khác nhau, không theo chu kỳ đều.
- `src/app.js`: render một frame từ thời gian tuyệt đối, không phụ thuộc frame trước.
- `design.json`: art-direction card để audit.
- `../scripts/render-example.mjs`: chụp frame qua Chromium và mã hóa MP4 bằng FFmpeg.

Dependencies chung được khai báo tại [`examples/package.json`](../package.json). Demo không tải ảnh, font, thư viện hình ảnh hoặc asset từ ngoài.

## Preview

Tại repo root:

```bash
npm --prefix examples install
npm --prefix examples run preview -- 2d-motion-source --host 127.0.0.1
```

Trang preview mở frame đầu làm ảnh tĩnh, không có controls. Để xem toàn bộ animation, render MP4:

```bash
npm --prefix examples run render -- --example=2d-motion-source --duration=12 --fps=30 --out=./examples/2d-motion-source/output.mp4
```

Có thể đổi `--fps`, `--duration` và `--out`. Renderer xuất đúng 720 × 1280 từ `window.renderAt(t)`, không dùng `requestAnimationFrame`, `Date.now()` hay `Math.random()`.

## Kiểm tra art direction

```bash
python3 scripts/audit_motion_design.py examples/2d-motion-source/design.json
```

Ví dụ editorial này chỉ là một hướng tham khảo, không phải preset bắt buộc.
