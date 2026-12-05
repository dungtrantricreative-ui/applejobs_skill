# Art direction & motion spec — chống "AI slop" bằng quyết định, không bằng cảm giác

"Trông giống AI" không phải tiêu chuẩn hình thức có đáp án đúng/sai. Các dấu hiệu dưới đây là heuristic: cần biện minh bằng nội dung, không phải bằng sở thích.

## Art-direction card (bắt buộc trước storyboard)

Ghi vào `art-direction.md`, tối đa 1 trang:

1. **Visual thesis**: người xem nên cảm thấy/hiểu điều gì, và vì sao hình ảnh này kể được điều đó?
2. **Material language**: một chất liệu cụ thể gắn với brief (bản vẽ kỹ thuật, nhãn bảo tàng, sổ tay hiện trường, cắt giấy, hoạt hình cel, low-poly PS1, phim tĩnh vật...). Đây là thư viện gợi ý, không phải preset bắt buộc.
3. **Palette** kèm lý do: 1 primary, 1 accent có vai trò duy nhất, 2–3 neutral có chroma thấp. Interpolate trong OKLCH/Lab, không interpolate sRGB. Màu không được là dấu hiệu duy nhất truyền ý nghĩa; chữ thường ≥4.5:1, chữ lớn ≥3:1.
4. **Typography roles**: headline / body / data-label, tối đa 1–2 family, tracking −1% đến −3% cho display, line-height 1.1–1.2 display / 1.4–1.6 body. Giữ chữ vừa khung, không hy sinh đọc để làm hiệu ứng.
5. **Motif**: một ẩn dụ xuyên suốt được biến đổi theo câu chuyện.
6. **Motion language**: 1 easing family (~90% chuyển động), base timing unit, stagger rhythm, intensity envelope, hold rule. Xem `motion-presets.md`.
7. **Banned list** (tên cụ thể) + cliché được phép **kèm lý do**.
8. **3 keyframe bằng chữ**: mở đầu / cao trào / kết.

Brief mở: đưa 2–3 hướng **khác nhau về bản chất** (khác world, chất liệu, thiết bị, form), không phải cùng một layout đổi màu.

## Brand intake

Nếu có brand: hỏi tối thiểu 6 câu — tên/sản phẩm, audience, cái cần quảng bá + link thật, cảm giác mong muốn, asset có sẵn, điều không được làm. Ghi `brand.md` (<300 từ) và `MOTION.md` (mọi hex + vai trò, font + size, timing in/hold/out, fps/easing, texture, 5 điều "never", 1 ví dụ shot-by-shot). Chỗ chưa biết ghi `ASK ME`, không đoán. Test "cheated logo": thay logo bằng đối thủ mà film vẫn đúng → đó là category film, chưa phải ý tưởng. Mọi số/ngày/tên phải có nguồn; số mẫu phải ghi rõ "illustrative".

## Banned mặc định (không có ngoại lệ)

- Page chrome trong khung hình: logo góc, kicker, counter, timecode, BPM/FPS/resolution, progress bar, bracket, shot/chapter number, watermark, title card trang trí, player UI. (Dụng cụ review được phép có chrome — nhưng đặt ở `review/`, không đặt trong artwork.)
- Chữ gõ máy từng ký tự + caret cho headline. Gõ phím chỉ được phép bên trong input box của chính sản phẩm.
- Bịa số liệu/date/testimonial/logo/screenshot để lấp chỗ trống. Logo có sẵn không được trace lại từ trí nhớ.
- Dùng màu làm tín hiệu duy nhất; chữ dưới ngưỡng đọc; nháy >3 lần/giây (và cẩn thận đỏ bão hòa / strobo toàn màn).

## Banned theo mặc định, được phép khi có lý do tên

- Gradient tím→xanh, cyan-on-dark, neon/glow làm nền, glass card, mesh gradient, hạt bay trang trí, HUD grid.
- Bounce/overshoot lạm dụng: tối đa ~9% chuyển động có overshoot, và **một** cú spring visible cho cả film.
- Fade/opacity-only làm entrance duy nhất.
- Cream paper + serif + mono label, ba card xếp hàng, focus drift sau khi đã landing, mọi shot đều fade+slide-up.
- Orbit camera liên tục làm thay thế shot design; số vật thể tùy ý để đạt quota.
- Đường chéo "dot becomes logo", chain transformation, giant cropped word.
- Sound-as-wallpaper: loop phẳng đúng BPM, hit ở mọi cut, không có khoảng lặng.

## Audit mỗi shot

- Frame có đúng **một hero** (≥40% khung hoặc rõ ràng nhất). Hai panel chỉ khi một panel lớn gấp ≥2 lần hoặc camera di chuyển giữa chúng.
- Mỗi chuyển động trả lời được: **nó thay đổi thông tin gì / vì sao người xem cần thấy?**
- Ba lớp: Hero/Primary, Support/Secondary, Texture/Ambient. Nếu hai element cạnh tranh nhau, hạ cấp một.
- Không lặp cơ học cùng một cú zoom/pop/orbit/parallax/stagger cho mọi cảnh. Có cảnh đứng yên để đọc, cảnh cắt nhanh để so sánh.
- Frame 0 không được trống/đen; hold có chủ đích được phép dài, nhưng không được chết vô lý do (xem `motion-presets.md`).

Nguồn: iart-ai motion-design-skills & kinetic-typography-skills, hyperframes `spec.md`/`look.md`/`story.md`, charlie947 brand-intake, motionmaxxing `slop.md`/`idea.md`, herk-edit-kit house-style, applejobs `design-quality-guide.md`.
