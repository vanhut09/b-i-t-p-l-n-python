# PROMPT_LOG.md – NHẬT KÝ SỬ DỤNG AI

## Lần 1: Đọc, phân tích tài liệu và phân tích yêu cầu lập trình Chapter 5
- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** [CẦN BỔ SUNG]
- **Chapter/phần công việc:** Chapter 5 – Một số vấn đề về tối ưu hóa (Tập/hàm lồi, quy hoạch tuyến tính, toàn phương, GD, Newton)
- **Mục tiêu sử dụng prompt:**
  - Trích xuất cấu trúc đề mục, định nghĩa, ký hiệu, công thức, điều kiện áp dụng và các ví dụ từ tài liệu `Math_for_ML_chapter5,6.pdf`.
  - Lập bản phân tích yêu cầu kỹ thuật (đầu vào, đầu ra, trường hợp biên, module dự kiến) trước khi lập trình.
- **Prompt đã sử dụng / mô tả ngắn:** Áp dụng quy trình **Prompt 01** (Đọc và phân tích tài liệu chapter) và **Prompt 02** (Phân tích yêu cầu trước khi lập trình) từ `prompt_templates.md`.
- **File được tạo/thay đổi:** Chưa tạo file mã nguồn (mới dừng ở bước phân tích tài liệu và yêu cầu).
- **Kết quả AI đề xuất:**
  - Tổng hợp các đề mục của Chương 5 (5.1 đến 5.3) và bảng công thức toán học chi tiết.
  - Chỉ ra 6 điểm mờ/sai khác trong PDF (lỗi in hệ phương trình trang 6, mâu thuẫn tính lồi/lõm của $x^\alpha$ trang 10–11, lỗi chỉ số trang 12–13, thiếu hệ số 2 ở khai triển bình phương khoảng cách trang 14, ngắt dòng trang 15, thiếu công thức chi tiết cho GD và Newton).
  - Đề xuất cấu trúc module dự kiến (`convexity.py`, `linear_programming.py`, `quadratic_programming.py`, `iterative_optimizers.py`, `demo.py`) và các trường hợp kiểm thử.
- **Phần thành viên đã kiểm tra và chỉnh sửa:** [CẦN BỔ SUNG]
- **Trạng thái:** cần kiểm tra

---

## Lần 2: Thống kê số lượng công thức cần lập trình trong Chapter 5
- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** [CẦN BỔ SUNG]
- **Chapter/phần công việc:** Chapter 5 – Phạm vi công thức triển khai code
- **Mục tiêu sử dụng prompt:** Xác định chính xác tổng số công thức toán học và mô hình bài toán trong Chương 5 cần chuyển thành mã nguồn Python theo đúng phạm vi phân công.
- **Prompt đã sử dụng / mô tả ngắn:** Hỏi danh sách và số lượng công thức cần chuyển thành code trong Chapter 5.
- **File được tạo/thay đổi:** Chưa tạo/sửa file.
- **Kết quả AI đề xuất:**
  - Liệt kê 14 công thức cốt lõi (12 công thức tường minh trong PDF thuộc nhóm Tập lồi, Hàm lồi, LP, QP; 2 công thức cập nhật của GD và Newton bổ sung từ tên gọi trong PDF) cùng 3 mô hình bài toán ứng dụng (Nhà xuất bản, cắt vật liệu, vận tải).
  - Loại trừ mục 5.3.3c (Quy hoạch hình học) do nằm ngoài bảng phân công của nhóm.
- **Phần thành viên đã kiểm tra và chỉnh sửa:** [CẦN BỔ SUNG]
- **Trạng thái:** cần kiểm tra

---

## Lần 3: Rà soát code kiểm tra tập lồi (Mục 5.2.1)
- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** [CẦN BỔ SUNG]
- **Chapter/phần công việc:** Chapter 5 – Module kiểm tra tập lồi (`convex`, `is_segment`, `in_hyperplane`, `in_halfspace`)
- **Mục tiêu sử dụng prompt:** Kiểm tra tính chính xác về mặt toán học và tiêu chuẩn lập trình đối với đoạn code tự viết cho phần tập lồi.
- **Prompt đã sử dụng / mô tả ngắn:** Áp dụng tiêu chí của **Prompt 05** (Rà soát và sửa lỗi code) để đánh giá 4 hàm xử lý tập lồi.
- **File được tạo/thay đổi:** [CẦN BỔ SUNG tên file code của thành viên]
- **Kết quả AI đề xuất:**
  - Xác nhận 4 công thức toán học được cài đặt đúng theo Mục 5.2.1.
  - Chỉ ra lỗi mức trung bình (sai số dấu phẩy động tại biên của `in_halfspace`, thiếu kiểm tra kích thước/kiểu dữ liệu/mảng rỗng) và mức thấp (thiếu docstring, cố định số điểm chia `20` trong `is_segment`).
  - Đề xuất phiên bản hoàn thiện kèm hàm `_validate_vector`, tham số sai số `tol`, docstring và gợi ý bổ sung hàm cho hình cầu đóng và tổ hợp lồi $k$ điểm.
- **Phần thành viên đã kiểm tra và chỉnh sửa:** [CẦN BỔ SUNG]
- **Trạng thái:** cần kiểm tra
```[cite: 1]

Bạn có thể sao chép nội dung trên vào file `PROMPT_LOG.md`, điền tên của mình vào mục `[CẦN BỔ SUNG]`, và cập nhật trạng thái thành `đã xác minh` sau khi bạn tự kiểm tra lại code và công thức[cite: 1].