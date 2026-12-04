# Art Direction cho Motion Graphics 2D — có chủ đích, không rập khuôn

Tài liệu này bổ sung một cổng kiểm duyệt mỹ thuật cho video 2D/Motion Graphics. “Trông giống AI” không phải là một hạng mục trong WCAG hay một tiêu chuẩn hình thức có đáp án đúng/sai. Các dấu hiệu dưới đây là heuristic: chúng mô tả những lựa chọn bị lặp lại trong clip tham khảo và cách làm cho lựa chọn hình ảnh bám sát nội dung hơn.

## Bài học từ clip tham khảo

Clip dọc bạn gửi có cấu trúc kể chuyện khá rõ: xưởng băng chuyền và dãy cửa hàng giúp chia nội dung thành các chương. Cảm giác rập khuôn chủ yếu xuất hiện khi nhiều tín hiệu quen cùng lặp lại: nền tím/hồng neon, chữ gradient vàng-hồng, viền phát sáng, cửa sổ UI nổi, các khung công nghệ trong không gian tối và những chuyển động camera tuyến tính hoặc vòng lặp. Từng thủ pháp có thể hợp với chủ đề riêng; vấn đề là dùng cả cụm mà không cần chứng minh vì sao chúng thuộc về câu chuyện này.

## Cổng duyệt Art Direction

Trước khi viết storyboard hoặc code, AI phải viết một câu “luận điểm thị giác”: **người xem nên cảm thấy/hiểu điều gì, và vì sao hình ảnh này là cách phù hợp để kể?** Sau đó xác định một chất liệu hình ảnh cụ thể gắn với nội dung, ví dụ trang báo, bản vẽ kỹ thuật, nhãn bảo tàng, sổ tay hiện trường, sơ đồ vận hành, cắt giấy, bảng ghi chú, hình khắc, hoạt hình cel, hoặc một hệ hình ảnh khác do brief gợi ra. Đây là thư viện gợi ý, không phải danh sách phong cách bắt buộc.

Chọn palette theo thương hiệu, văn hóa, đối tượng và sắc thái câu chuyện. Tím, neon, gradient hay glow không bị cấm; hãy yêu cầu AI nêu rõ vai trò và lý do của từng lựa chọn. Tránh mặc định “nền tối + tím điện + hồng neon + cyan + glow + glass UI” nếu nội dung không nói về thế giới đó. Dùng màu để tạo phân cấp; không dựa vào màu sắc như dấu hiệu duy nhất để phân biệt ý nghĩa. Quy tắc 60–30–10 chỉ là một điểm khởi đầu tùy chọn, không phải luật thiết kế.

Ghi ra các vai trò typography (headline, body, data/label), cách dùng chữ hoa/thường, độ đậm, căn lề và giới hạn số kiểu chữ. Ưu tiên một tương phản có chủ đích giữa tiêu đề và phần giải thích hơn là làm mọi chữ cùng to, dày, có viền và bóng. Giữ nội dung chữ ngắn vừa với khung hình, không hy sinh khả năng đọc để tạo hiệu ứng.

Với mỗi chuyển động, ghi hai điều: **nó làm thay đổi điều gì trong thông tin?** và **vì sao người xem cần thấy nó?** Chuyển động có thể dẫn mắt, cho thấy quan hệ nhân-quả, mở một lớp thông tin, so sánh, giải thích cấu tạo hoặc tạo nhịp cảm xúc. Nếu chỉ để “trông bắt mắt”, hãy bỏ hoặc giảm nó. Các hướng dẫn Apple khuyến nghị dùng motion có mục đích, không để nó lấn át nội dung và tránh animation thừa; Carbon cũng phân biệt chuyển động tiết chế với chuyển động biểu cảm và dành kiểu biểu cảm cho khoảnh khắc quan trọng [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion) [Carbon: Motion](https://carbondesignsystem.com/building-blocks/foundations/motion/).

Dùng các chuyển tiếp để giữ quan hệ giữa cảnh khi có quan hệ đó: một vật thể tiếp tục qua cảnh mới, một đường kẻ trở thành biểu đồ, hoặc một hình dạng biến đổi thành hình khác. Material Design mô tả persistent elements/container transform như cách làm mối quan hệ trước–sau rõ hơn; đây là gợi ý về tính liên tục, không phải preset bắt buộc cho video [Material Design: Transitions](https://m3.material.io/styles/motion/transitions).

## Hạn chế cliché mà không cấm sáng tạo

Không bật đồng thời quá nhiều thủ pháp làm “bề mặt công nghệ”: glow, viền neon, hologram, glassmorphism, particle bay, grid HUD, gradient cầu vồng và các panel nổi. Chọn tối đa một vài thủ pháp thật sự hỗ trợ nội dung; nếu giữ, hãy xác định chức năng cụ thể của chúng. Tránh lặp cùng một cú zoom, pop-up, orbit, parallax hoặc stagger cho mọi cảnh. Thay đổi nhịp và chất liệu theo nội dung: có cảnh giữ yên để đọc, cảnh cắt nhanh để so sánh, cảnh chuyển động hữu cơ, cảnh đồ họa phẳng, cảnh có chiều sâu.

Ưu tiên dấu vết thiết kế đặc thù: tư liệu thật do người dùng cấp, vật liệu cụ thể, hình vẽ có chủ đích, layout lấy từ ngữ cảnh, một ẩn dụ xuyên suốt được biến đổi qua câu chuyện. Không tự bịa số liệu, logo, screenshot hay chi tiết thương hiệu để lấp chỗ trống; dùng placeholder được ghi rõ hoặc hỏi lại khi chi tiết đó quan trọng.

Không ép mọi tác phẩm vào phong cách editorial giấy kem hoặc bảng màu đất của ví dụ đi kèm. Ví dụ chỉ chứng minh mã nguồn có thể tạo ra một ngôn ngữ hình ảnh khác neon-tech; mỗi brief cần tự chọn art direction riêng.

## Khả năng đọc và chuyển động an toàn

Dùng tương phản đủ cao cho chữ quan trọng và kiểm tra trên kích thước màn hình mục tiêu. WCAG 2.2 đặt ngưỡng tối thiểu 4.5:1 cho chữ thường và 3:1 cho chữ lớn theo tiêu chí 1.4.3; WCAG cũng nói không nên dùng màu sắc làm phương tiện duy nhất để truyền đạt thông tin theo tiêu chí 1.4.1 [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/).

Nếu phát hành video có nhấp nháy, kiểm tra tiêu chí 2.3.1 của WCAG. Giới hạn không quá 3 lần nháy trong bất kỳ một giây nào là một quy tắc thực hành dễ áp dụng, nhưng tiêu chí có điều kiện về diện tích và mức chớp; không coi con số đó là phép thử đầy đủ cho mọi cảnh. Cẩn trọng hơn với đỏ bão hòa, đảo sáng tối và strobo toàn màn hình [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/).

Nếu repo cũng cung cấp preview tương tác, tôn trọng `prefers-reduced-motion` hoặc cho phép người xem tự scrub/tắt chuyển động. Kỹ thuật W3C nêu media query này như một phương án để giảm animation do tương tác kích hoạt; đó là hướng dẫn kỹ thuật, không phải tiêu chuẩn thẩm mỹ cho mọi video xuất file [W3C Technique C39](https://www.w3.org/WAI/WCAG21/Techniques/css/C39.html).

## Checklist trước khi render

- Có thể tóm tắt luận điểm hình ảnh và lý do chọn chất liệu trong 1–2 câu không?
- Màu, font, vật liệu, biểu tượng và chuyển động có gắn với chủ đề/thương hiệu, hay chỉ là preset đẹp mắt?
- Mỗi cảnh có thay đổi thông tin, cảm xúc hoặc quan hệ không gian? Chuyển động nào không trả lời được “để làm gì” có thể bỏ không?
- Mẫu chuyển động, bố cục và điểm nhấn có bị lặp cơ học từ cảnh này sang cảnh khác không?
- Có đủ khoảng đọc cho chữ, tương phản cần thiết, kích thước phù hợp màn hình dọc/ngang và không phụ thuộc riêng vào màu không?
- Có dữ liệu/ảnh/logo/UI nào bị bịa thay vì được cung cấp hoặc ghi rõ là minh họa không?
- Nếu chọn neon/glow/gradient/purple-tech, brief có lý do cụ thể cho lựa chọn đó không? Nếu không, hãy đề xuất một art direction khác dựa trên nội dung.

## Yêu cầu cho AI

Trước khi code, trả về một art-direction card ngắn gồm: luận điểm thị giác; thể loại/chất liệu; palette kèm lý do; vai trò typography; một motif/ẩn dụ riêng; motion language; các cliché cần tránh **trừ khi brief biện minh cho chúng**; cùng 2–3 keyframe mô tả bằng chữ. Nếu đầu vào chưa đủ, đưa ra một hướng có cơ sở và nêu giả định thay vì mặc định neon/tím.
