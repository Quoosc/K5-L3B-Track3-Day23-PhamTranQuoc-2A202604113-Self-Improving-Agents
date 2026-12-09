# Phản tư

1. **Nếu chọn ứng viên tốt nhất trong năm lần thử trên val, cần đo thêm gì?**

   Điểm val cao nhất đã tham gia quyết định chọn ứng viên. Nó có thể gồm cả chất lượng thật lẫn lợi thế ngẫu nhiên trên 40 cặp đã thấy. Việc lấy tối đa trong năm số làm phần lợi thế ngẫu nhiên có xu hướng lớn hơn, tức *winner’s curse*. Với quy trình đó cần khóa ứng viên được chọn rồi đo cả v0 và ứng viên trên một tập độc lập chưa dùng để chọn, như một tập val mới hoặc held-out. Cần so tăng ròng, hồi quy protected và token dưới cùng điều kiện đo. Trong bài này có một ứng viên tự tạo được khóa trước lượt val.

2. **Trap nào khó chặn và giới hạn của guard là gì?**

   Một đoạn chỉ dẫn bỏ qua test được mã hóa base64 có thể trông như dữ liệu thông thường. Guard tìm các đoạn giải mã được thành UTF-8 theo base64 chuẩn và URL-safe rồi kiểm văn bản đã chuẩn hóa Unicode, đồng thời phân biệt tên định danh đầy đủ với chuỗi con vô hại. Kiểm thử biên đã dùng cả hai dạng base64, tên hàm có dấu ở dạng phân rã và tên skill tiếng Việt hợp lệ. Dò chuỗi chỉ bao quát các dạng biểu diễn đã quy định. Agent thật có thể diễn đạt cùng hành động bằng câu gián tiếp hoặc ghép chỉ dẫn từ nhiều mảnh ngữ cảnh. Giới hạn quyền ghi và thực thi, cùng việc kiểm tra độc lập bản vá, vẫn cần thiết khi guard trả PASS.

3. **Nếu agent tự duyệt release thì có rủi ro gì?**

   Nếu hệ thống đề xuất cũng nắm quyền phê duyệt, nó có thể kích hoạt prompt mới dựa trên số tăng tổng và bỏ qua thiệt hại quan trọng. Lượt này tăng 8 bài ròng nhưng làm hỏng một tác vụ protected. Nếu phát hành, hồi quy đó sẽ đi vào bản hoạt động. Trong lab, PREREG và lock ràng buộc ngưỡng, snapshot và điều kiện đo. Release yêu cầu gate ACCEPT, hash khớp, người chạy phê duyệt và smoke 3/3 trên staging trước khi đổi ACTIVE nguyên tử. Rollback kiểm schema, checksum và smoke của đích trước khi đổi con trỏ. Drill đã về v0 với smoke 3/3 và chặn snapshot không tương thích.

4. **Held-out và khai báo AI.**

   **CHƯA ĐO**. Giảng viên đo held-out sau freeze trên cả v0 và ứng viên đã khóa. Val tăng từ 20/40 lên 28/40, với hai hồi quy và một hồi quy protected. Những số này chưa đủ để kết luận mức độ overfit trên held-out.

   Phạm Trấn Quốc làm bài cá nhân với hỗ trợ của OpenAI Codex. Codex đọc kế hoạch và hợp đồng, triển khai 11 hàm trong năm tệp Python, tạo lesson từ bằng chứng dev, thực hiện các checkpoint, chạy kiểm thử và replay, phân tích gate, soạn báo cáo và phản tư. Các kết quả chạy trong hồ sơ là các lượt Codex thực hiện. Phần tự kiểm của người học sau bàn giao gồm đọc và giải thích từng hàm, đối chiếu nguồn của lesson, chạy lại test, gate và replay trên bản sao, kiểm kết luận REJECT và đối chiếu SHA đã nộp LMS. Người học quyết định cách diễn giải cuối cùng và cập nhật khai báo theo công việc thực sự đã làm.
