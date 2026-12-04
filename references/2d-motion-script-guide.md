# Bộ Quy Tắc Viết Kịch Bản 2D Motion Graphics, Kinetic Typography & Infographic

Tài liệu này dùng để **người dùng tự viết kịch bản** hoặc **đưa cho AI làm chuẩn đầu vào** cho các video **2D Motion Graphics, Chữ động (Kinetic Typography), Giải thích kiểu Vox (Editorial Explainer), và Biểu đồ dữ liệu (Infographic)**.

Các quy tắc này là gợi ý, không phải preset bắt buộc. Trước khi code, hãy đọc [`design-quality-guide.md`](./design-quality-guide.md) để chọn art direction riêng theo nội dung và tránh mặc định một vẻ ngoài “AI”.

---

## 1. Bố Cục & Thứ Tự Thị Giác (Staging & Visual Hierarchy)
- **Một ý chính mỗi nhịp (One Focal Idea per Beat):** Không nhồi nhét 4–5 khối chữ và biểu đồ xuất hiện cùng lúc trên 1 khung hình. Dọn sân khấu (làm mờ `25%` hoặc đẩy khối cũ ra) trước khi đưa khối mới vào.
- **Lưới căn chỉnh & Khoảng thở (Grid & Negative Space):** Chừa tối thiểu **30–40% khoảng trống** xung quanh chủ thể chính để mắt người xem không bị ngợp.
- **Độ tương phản kích thước (Scale Hierarchy):** Tiêu đề chính lớn gấp **2,5–3 lần** chữ phụ; con số thống kê trọng tâm chiếm ít nhất 40% chiều cao khung hình.

## 2. Màu Sắc Có Chủ Đích
- Chọn palette theo thương hiệu, đề tài, văn hóa và cảm xúc cần truyền tải; ghi rõ vai trò của nền, chữ, accent và màu dữ liệu.
- Có thể dùng 2–5 token màu để bắt đầu, nhưng đây không phải giới hạn hay tiêu chuẩn phổ quát. Quy tắc 60–30–10 chỉ là heuristic tùy chọn, không phải luật.
- Tím, neon, gradient và glow không bị cấm. Không tự động dùng cả cụm nền tối + tím/hồng/cyan + glow + panel kính nếu không có lý do từ brief.
- Kiểm tra tương phản chữ; không dùng màu làm cách duy nhất để phân biệt dữ liệu. Xem [`design-quality-guide.md`](./design-quality-guide.md) để biết checklist và nguồn WCAG.

## 3. Chữ Động Có Ngữ Nghĩa (Semantic Kinetic Typography)
- Tệp SRT/voiceover dùng để canh nhịp và hiểu nội dung, không tự động chép thành phụ đề. Chỉ đưa tiêu đề, cụm từ khóa, nhãn hoặc callout lên hình khi chúng có vai trò trong bố cục; phụ đề lời thoại chỉ thêm khi người dùng yêu cầu.
- **Chia nhỏ tới từng Từ / Dòng (Granularity):** Không bật cả câu dài cùng lúc; cho từng từ hoặc cụm từ xuất hiện lệch nhịp **0,08–0,14 giây (3–6 frames)** theo hướng đọc (trái → phải, hoặc nổ từ tâm ra).
- **Chuyển động mang tính cách:** Từ mang nghĩa *nhanh/sốc* phải lao vào dứt khoát; từ mang nghĩa *nặng/quan trọng* phải rơi xuống có độ nảy nhẹ (**Overshoot 105% → 100%**); dấu `?` xuất hiện có độ ngập ngừng.
- **Tốc độ đọc thực tế:** Đảm bảo người xem kịp đọc (~40–60ms/ký tự) trước khi chuyển nhịp.

## 4. Vật Lý Chuyển Động (Easing, Anticipation & Follow-Through)
- Chọn easing theo chất liệu, khoảng cách và nhịp. Linear, ease, spring, anticipation hay overshoot đều có thể đúng nếu phù hợp; đừng thêm hiệu ứng chỉ vì đang phổ biến.
- Dùng anticipation/follow-through khi chúng làm hành động dễ đọc hoặc có trọng lượng; độ lệch 0,08–0,14s là một điểm thử, không phải trị số bắt buộc.
- Mỗi chuyển động ghi rõ mục đích: dẫn mắt, giải thích quan hệ, thay trạng thái, tạo nhịp hay nhấn cảm xúc.

## 5. 5 Kỹ Thuật Kinh Điển Kiểu Vox & Apple Keynote
1. **Highlighted Label (Nhãn dạ quang):** 2–6 từ khóa in hoa đặt trên nền màu đặc, quét từ trái sang phải như nét bút đánh dấu.
2. **Document Zoom & Highlight:** Đưa ảnh chụp tài liệu/tin nhắn/bài báo lên màn hình, zoom nhẹ vào dòng quan trọng và kéo vệt sáng vàng ngang qua câu đó.
3. **SVG Path & Map Tracing:** Vẽ đường nối từ điểm A → B, vẽ khung viền hoặc mũi tên chỉ dẫn bằng hiệu ứng nét vẽ chạy dần (`stroke-dashoffset`).
4. **Animated Data Comparison:** Biểu đồ cột/tròn tăng dần từ `0 → giá trị thật`, kết hợp so sánh trực quan (ví dụ: cột 5.000đ bé xíu cạnh cột 6.000.000đ cao chạm trần).
5. **2.5D Paper/UI Parallax:** Tách nền – thẻ trung cảnh – nhãn tiền cảnh thành 3 lớp trượt lệch tốc độ (zoom chậm 3–5% tạo chiều sâu mà không cần dựng 3D nặng).

## 6. Nhịp Trong 2D Motion Graphics
Không giữ một bố cục không đổi quá lâu nếu nội dung cần phát triển. Mốc 3 giây là lời nhắc kiểm tra xem khán giả có nhận được thay đổi có ý nghĩa hay không; không bắt buộc phải cut/zoom/pop-up đúng mỗi 3 giây. Thay đổi có thể nằm ở bố cục, điểm nhấn, hình vẽ, dữ liệu, hoặc một khoảng dừng có chủ đích.

---

## 7. Mẫu Viết Từng Cú Máy 2D (Copy cho AI hoặc tự điền)

```text
[BEAT 01 | 0.0s - 2.5s]
- Lời thoại/ý nghĩa: "..."
- Luận điểm hình ảnh: ...
- Bố cục: ...
- Art direction: chất liệu, palette và vai trò typography ...
- Hành động và mục đích chuyển động: ...
- Quan hệ với Beat 02: ...
- Cliché cần tránh trừ khi có lý do cụ thể: ...
```
