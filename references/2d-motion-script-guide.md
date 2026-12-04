# Bộ Quy Tắc Viết Kịch Bản 2D Motion Graphics, Kinetic Typography & Infographic

Tài liệu này dùng để **người dùng tự viết kịch bản** hoặc **đưa cho AI làm chuẩn đầu vào** cho các video **2D Motion Graphics, Chữ động (Kinetic Typography), Giải thích kiểu Vox (Editorial Explainer), và Biểu đồ dữ liệu (Infographic)**.

---

## 1. Bố Cục & Thứ Tự Thị Giác (Staging & Visual Hierarchy)
- **Một ý chính mỗi nhịp (One Focal Idea per Beat):** Không nhồi nhét 4–5 khối chữ và biểu đồ xuất hiện cùng lúc trên 1 khung hình. Dọn sân khấu (làm mờ `25%` hoặc đẩy khối cũ ra) trước khi đưa khối mới vào.
- **Lưới căn chỉnh & Khoảng thở (Grid & Negative Space):** Chừa tối thiểu **30–40% khoảng trống** xung quanh chủ thể chính để mắt người xem không bị ngợp.
- **Độ tương phản kích thước (Scale Hierarchy):** Tiêu đề chính lớn gấp **2,5–3 lần** chữ phụ; con số thống kê trọng tâm chiếm ít nhất 40% chiều cao khung hình.

## 2. Bảng Màu Kỷ Luật (60–30–10 Color Rule)
- **60% Màu nền (Base):** Nền tối sâu (`#0B0F19`) hoặc giấy kem editorial (`#F8F5EE`) có hạt nhiễu nhẹ (grain/halftone).
- **30% Màu bề mặt (Surface/Ink):** Thẻ nội dung, chữ chính có độ tương phản cao (`#FFFFFF` trên nền tối, `#111827` trên nền sáng).
- **10% Màu nhấn duy nhất (Accent):** Chỉ dùng 1 màu nhấn chủ đạo (Vàng hổ phách, Đỏ son hoặc Xanh neon) cho từ khóa đắt giá, vệt bút dạ quang (highlighter) và cột dữ liệu chiến thắng.

## 3. Chữ Động Có Ngữ Nghĩa (Semantic Kinetic Typography)
- **Chia nhỏ tới từng Từ / Dòng (Granularity):** Không bật cả câu dài cùng lúc; cho từng từ hoặc cụm từ xuất hiện lệch nhịp **0,08–0,14 giây (3–6 frames)** theo hướng đọc (trái → phải, hoặc nổ từ tâm ra).
- **Chuyển động mang tính cách:** Từ mang nghĩa *nhanh/sốc* phải lao vào dứt khoát; từ mang nghĩa *nặng/quan trọng* phải rơi xuống có độ nảy nhẹ (**Overshoot 105% → 100%**); dấu `?` xuất hiện có độ ngập ngừng.
- **Tốc độ đọc thực tế:** Đảm bảo người xem kịp đọc (~40–60ms/ký tự) trước khi chuyển nhịp.

## 4. Vật Lý Chuyển Động (Easing, Anticipation & Follow-Through)
- **Cấm chuyển động đều (No Linear Motion):** Mọi chuyển động 2D phải có gia tốc (*Ease In & Ease Out* hoặc *Spring Physics*).
- **Anticipation (Lấy đà):** Trước khi phóng to hoặc trượt sang phải, cho vật thể nhún nhẹ ngược lại 4–6px trong 2–3 frames để tạo cảm giác có trọng lượng.
- **Follow-Through (Độ trễ nối tiếp):** Biểu tượng vào trước → Tiêu đề vào sau 0,1s → Đường gạch chân/Highlight quét sau 0,1s.

## 5. 5 Kỹ Thuật Kinh Điển Kiểu Vox & Apple Keynote
1. **Highlighted Label (Nhãn dạ quang):** 2–6 từ khóa in hoa đặt trên nền màu đặc, quét từ trái sang phải như nét bút đánh dấu.
2. **Document Zoom & Highlight:** Đưa ảnh chụp tài liệu/tin nhắn/bài báo lên màn hình, zoom nhẹ vào dòng quan trọng và kéo vệt sáng vàng ngang qua câu đó.
3. **SVG Path & Map Tracing:** Vẽ đường nối từ điểm A → B, vẽ khung viền hoặc mũi tên chỉ dẫn bằng hiệu ứng nét vẽ chạy dần (`stroke-dashoffset`).
4. **Animated Data Comparison:** Biểu đồ cột/tròn tăng dần từ `0 → giá trị thật`, kết hợp so sánh trực quan (ví dụ: cột 5.000đ bé xíu cạnh cột 6.000.000đ cao chạm trần).
5. **2.5D Paper/UI Parallax:** Tách nền – thẻ trung cảnh – nhãn tiền cảnh thành 3 lớp trượt lệch tốc độ (zoom chậm 3–5% tạo chiều sâu mà không cần dựng 3D nặng).

## 6. Luật 3 Giây Trong 2D Motion Graphics
Không để màn hình đứng yên quá **3,0 giây**. Cứ ≤ 3 giây phải có ít nhất 1 biến đổi: *đổi bố cục lưới, quét highlight mới, nhảy số biểu đồ, lật thẻ UI, hoặc cắt sang cảnh chèn tài liệu*.

---

## 7. Mẫu Viết Từng Cú Máy 2D (Copy cho AI hoặc tự điền)

```text
[BEAT 01 | 0.0s - 2.5s]
- Lời thoại (SRT): "..."
- Bố cục & Thứ tự (Staging): Nền kem #F8F5EE có hạt grain; 1 thẻ tài liệu nằm lệch trái, bên phải trống 40%.
- Hành động 2D & Vật lý: Thẻ tài liệu trượt từ dưới lên bằng Spring (có Anticipation -4px); vệt highlight vàng quét ngang dòng chữ chính trong 0.6s.
- Kinetic Text (1-4 từ): "6.000.000 VNĐ" (từng chữ bật nảy lệch 0.08s, Overshoot 105%).
- Chuyển tiếp sang Beat 02: Zoom nhẹ 5% vào con số -> Match Cut sang biểu đồ cột.
```
