# Báo cáo quyết định

## Điều kiện đo

| Mục | Ghi nhận |
|---|---|
| Mode và model thực dùng | _(điền)_ |
| Lý do chọn ngưỡng trước val | Chốt mức tăng ròng tối thiểu 4 bài (+10 pp trên 40 cặp) để thay đổi có ích thực tế. Cho tối đa 2 hồi quy thường, 0 hồi quy protected và 0 lỗi critical để giới hạn rủi ro. Giới hạn tăng token 20% để khống chế chi phí context. Báo p và CI để định lượng bất định, giữ significance tắt và alpha 0,10 để quyết định dựa vào các ngưỡng vận hành đã chốt. Registry yêu cầu smoke 3/3. |
| Có dùng ứng viên mẫu hoặc sửa tay không | _(điền)_ |

### Giả thuyết và dự đoán trước val

Cụm `dedupe:edge_order` được chọn vì cả ba tác vụ đều qua ví dụ công khai và trượt ở lần đo đầu với tag `edge_order`. Trong `dev-dedupe-0ca8583033` và `dev-dedupe-8b4a15e2ea`, issue yêu cầu giữ lần xuất hiện đầu và chấp nhận phần tử kiểu list, còn source dùng `sorted(set(items))` sau khi lọc sentinel. Câu đầu của lesson nhắc lọc sentinel và so sánh bằng nhau để giữ thứ tự mà vẫn chấp nhận list. Các issue đó và `dev-dedupe-d3da4beb4a` yêu cầu hỗ trợ đảo đầu ra. Câu thứ hai quy định đảo kết quả sau khử trùng lặp, vì sắp đầu vào theo chiều ngược không tương đương với đảo thứ tự xuất hiện đầu tiên.

Dự đoán trước khóa là +7,5 pp, tương ứng tăng ròng 3 trên 40 cặp nếu sửa được một số biến thể cùng lỗi. Dự đoán token +15% dựa trên khoảng 69 token bổ sung theo ước lượng độ dài của lesson so với khoảng 400–465 token mỗi tác vụ trong các cụm dev, có tính đến khả năng độ dài bản vá đổi. Chỉ dẫn gắn riêng với khử trùng lặp. Nếu bị áp rộng sang tác vụ cần thứ tự sắp xếp rõ ràng, kết quả có thể hồi quy.

## Bảng từ bằng chứng

Chạy `python run.py report-tables` để sinh bảng sau. Không sửa tay.

<!-- tables:auto -->
| Chỉ số | Kết quả |
|---|---|
| Cấu hình khóa, ứng viên và cụm dev | _(điền)_ |
| Dự đoán, bảng ghép cặp và thống kê | _(điền)_ |
| Token, quyết định và rollback | _(điền)_ |
<!-- /tables:auto -->

## Lập luận

| Mục | Phân tích |
|---|---|
| Mỗi câu thêm vào dựa trên bằng chứng dev nào (task_id, bạn thấy gì) | _(điền)_ |
| Quyết định là gì, mỗi lý do ứng với ngưỡng nào | _(điền)_ |
| Δpass và Δtoken: dự đoán so với đo thật | _(điền)_ |
| Bài nào đổi đạt/trượt, thuộc nhóm lỗi nào. Nêu ít nhất một bài bị làm hỏng (c), nếu không có ghi c = 0 | _(điền)_ |
| Val còn hạn chế gì (ít mẫu, thiên lệch khi chọn ứng viên) | _(điền)_ |
| Held-out so với val, chưa có thì ghi CHƯA ĐO | _(điền)_ |
| Bước tiếp theo và cách kiểm chứng | _(điền)_ |
