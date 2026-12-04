# Dàn cảnh 3D nhiều lớp và choreography theo câu chuyện

Mục tiêu là tăng độ phong phú và tính điện ảnh mà không biến “phức tạp” thành nhồi thêm đạo cụ. Không có số lượng vật thể, kiểu máy quay hay phong cách duy nhất phải dùng cho mọi video. Độ phức tạp nên xuất phát từ brief, thời lượng và thông tin cần truyền đạt.

## Xây cảnh bằng quan hệ, không bằng số lượng

Trước khi dựng, xác định vai trò của từng cụm trong shot:

- **Chủ thể/hành động chính:** thứ khán giả cần nhìn hoặc điều đang thay đổi.
- **Đạo cụ nhân-quả:** vật thể tương tác, làm lộ nguyên nhân, cản trở hoặc kích hoạt hành động.
- **Lớp bối cảnh:** môi trường, kiến trúc, công cụ, vật liệu hay dấu vết cho biết đây là nơi nào và tại sao nó quan trọng.
- **Chi tiết/quy mô:** vật nhỏ, ký hiệu, kết cấu, bóng, bụi hoặc hạt chỉ thêm khi chúng hỗ trợ scale, cảm xúc hay thông tin.

Một shot có thể chỉ cần một vật thể nếu ý tưởng cần sự cô lập. Một shot khác có thể cần nhiều vật thể đồng thời, các lớp gần/xa và các nhóm chuyển động khác nhau. Hãy tăng mật độ khi nó làm rõ thế giới, cơ chế hoặc stakes; loại bỏ đạo cụ trang trí không đóng vai trò.

Dựng ít nhất ba trạng thái thị giác có khác biệt thật trong một video vừa đủ dài: trạng thái mở bối cảnh, trạng thái khám phá/biến đổi và trạng thái tiết lộ/kết luận. Đây là khung tham khảo chứ không phải cấu trúc bắt buộc; brief có thể cần một cú one-shot, một vòng lặp, montage, chuỗi cắt nhanh hoặc nhịp lặng.

Cho các cụm vật thể có quan hệ theo thời gian: ráp/tách, truyền lực, va chạm, xếp lớp, biến đổi hình dạng, mở khoang, trao đổi vật, nhân bản, phá vỡ rồi tái cấu trúc, phản chiếu hoặc tương tác với môi trường. Không chỉ animate scale/rotation của từng object độc lập. Đặt key poses và các trạng thái trước–sau; xác định thứ tự hành động để khán giả hiểu vật nào tác động vật nào.

## Camera là một góc nhìn được đạo diễn, không phải OrbitControls mặc định

Camera orbit có thể đúng khi cần khảo sát form hoặc cho thấy một vật thể ba chiều. Nhưng orbit đều, tốc độ không đổi, lặp lại suốt video thường không tạo thêm thông tin. Chỉ dùng orbit khi nó hé lộ một mặt, lớp hoặc quan hệ mới; dừng/cắt khi mục tiêu quan sát đã hoàn tất.

Tùy ý tưởng, hãy kết hợp có chủ đích các cú máy: wide/establishing; low/high/top-down; push/pull; tracking theo vật đang chuyển động; lateral move để hé lộ lớp che; crane; macro/insert; rack-focus giả lập; locked-off; whip hoặc match cut; dolly zoom khi có lý do kịch tính. Không cần dùng đủ các loại này.

Mỗi shot ghi rõ: vị trí camera; điểm nhìn/target; khoảng cách; hướng chuyển động; lens/FOV dự kiến; tiền cảnh–trung cảnh–hậu cảnh nếu cần; và thông tin camera reveal hoặc giấu. Chọn tiêu cự cùng bố cục theo mục tiêu, không chỉ thay FOV để tạo vẻ “điện ảnh”. Tài liệu camera của Blender mô tả quan hệ giữa focal length và field of view: tiêu cự dài thu hẹp FOV, tiêu cự ngắn mở rộng FOV; dùng khác biệt đó để điều khiển phối cảnh thay vì lặp một ống kính [Blender Manual: Cameras](https://docs.blender.org/manual/en/latest/render/cameras.html).

Không bắt buộc camera phải di chuyển liên tục. Camera đứng yên trong khi vật thể, ánh sáng, tiêu điểm hoặc quan hệ lớp thay đổi có thể mạnh hơn một đường bay vô cớ. Ngược lại, khi camera di chuyển, hãy dùng foreground parallax, occlusion, reveal, follow/lead, thay đổi target hoặc điểm dừng để người xem cảm thấy máy đang khám phá không gian.

## Choreography cho toàn bộ khung hình

Lên timeline song song cho bốn lớp thay đổi: **vật thể**, **camera**, **ánh sáng/môi trường**, **đồ họa/chữ**. Mỗi beat không cần làm cả bốn lớp cùng chuyển động; chọn lớp có vai trò rõ nhất và để các lớp còn lại giữ nhịp hoặc tạo tương phản.

Dùng staging để ưu tiên nhìn: chủ thể chính đọc được trước; chuyển động phụ có biên độ/tốc độ thấp hơn hoặc lệch nhịp; chi tiết nền không cạnh tranh. Tạo một điểm dừng ngắn sau reveal hoặc punchline khi nội dung cần thời gian đọc. Không áp luật “mọi thứ phải đổi liên tục”; luật 3 giây là nhắc kiểm tra xem người xem có nhận được thay đổi có ý nghĩa, không phải yêu cầu rung/lắc/zoom trong từng khung hình.

## Chất liệu, ánh sáng và độ phong phú

Đặt câu hỏi “vật này làm bằng gì, được tạo ra ở đâu, đã sử dụng thế nào?” rồi chọn shader, roughness, edge, wear, translucency, refraction, subsurface, decal, vết xước và bóng theo câu trả lời. Procedural texture tốt khi tạo dấu vết phù hợp; không thêm grain/particles chỉ để che bề mặt trống.

Tạo nguồn sáng có động cơ từ thế giới: cửa sổ, đèn bàn, đèn xe, màn hình, phản xạ môi trường, đèn sân khấu hoặc một nguồn trừu tượng có lý do. Dùng nhiều nguồn sáng khi cần tách hình khối; không mặc định key/fill/rim giống nhau cho mọi tác phẩm. Độ phức tạp có thể đến từ sự khác nhau giữa vật liệu và phản xạ thay vì tăng số lượng đèn.

## Mở rộng sáng tạo thay vì đóng khung

Art direction có thể là stylized, miniature, photoreal, stop-motion, archival, surreal, industrial, organic, abstract, procedural hoặc một kết hợp phù hợp brief. Không mặc định đồng hồ, sản phẩm công nghệ, studio đen, tím-neon hay exploded view. Không biến quy trình này thành quota “10 vật thể, 3 camera move, 3 light”. Đề xuất ít nhất hai hướng nếu brief còn mở; chọn hướng theo ý nghĩa, không theo công thức.

## Cổng duyệt shot 3D

Trước khi code, trả lời ngắn:

1. Chủ thể và hành động chính là gì? Vật thể nào gây ra/thể hiện kết quả?
2. Vì sao mỗi cụm phụ xuất hiện; cụm nào có thể bỏ mà ý nghĩa không đổi?
3. Điều gì thay đổi trong shot: vật thể, quan hệ, góc nhìn, ánh sáng, chất liệu, scale hay nhịp?
4. Camera di chuyển để khám phá/reveal/follow điều gì? Nếu bỏ đường camera này, khán giả mất thông tin gì?
5. Shot nào cần camera đứng yên để người xem đọc được chuyển động của đối tượng?
6. Toàn bộ camera path có lặp lại một orbit/push-in duy nhất không? Nếu có, hãy tạo shot grammar khác nhau dựa trên nội dung.
7. Mỗi bối cảnh có ít nhất một chi tiết riêng từ brief, thay vì chỉ là set “sci-fi room” hoặc “dark studio” dùng lại không?
8. Kết thúc có biến đổi hoặc hệ quả nhìn thấy được không?
