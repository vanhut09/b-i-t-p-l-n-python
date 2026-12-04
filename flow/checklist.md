# CHECKLIST.md – KIỂM TRA HOÀN THÀNH CÔNG VIỆC

Checklist này dùng để theo dõi hai phần: **soạn bộ prompt** và **triển khai code Chapter 6**. Đánh dấu hoàn thành chỉ khi đã có file hoặc bằng chứng kiểm tra tương ứng.

---

## A. PHẦN SOẠN PROMPT

### A1. Chuẩn bị
- [X] Đã đọc yêu cầu phân công công việc của nhóm.
- [X] Đã xác định rõ phạm vi prompt phục vụ dự án Toán máy học.
- [X] Đã xác định các file và quy tắc cần tuân thủ (`README.md`, `RULES.md`, cấu trúc thư mục).
- [X] Đã có tài liệu PDF đúng chapter để làm căn cứ.

### A2. Nội dung `prompt_templates.md`
- [X] Có prompt đọc và phân tích tài liệu chapter.
- [X] Có prompt phân tích yêu cầu trước khi lập trình.
- [X] Có prompt hỗ trợ viết code Chapter 6.
- [X] Có prompt tạo bộ kiểm thử Pytest.
- [X] Có prompt rà soát và sửa lỗi code.
- [X] Có prompt soạn `specs.md`.
- [X] Có prompt ghi nhật ký sử dụng AI vào `PROMPT_LOG.md`.
- [X] Có prompt kiểm tra trước khi commit Git.
- [X] Các prompt nêu rõ vai trò, đầu vào, nhiệm vụ và định dạng đầu ra.
- [X] Các prompt yêu cầu không bịa công thức, số liệu, log hoặc kết quả kiểm thử.
- [X] Có hướng dẫn thứ tự sử dụng prompt.
- [X] Nội dung prompt đã được thành viên đọc và chỉnh sửa.

### A3. Kiểm tra và bàn giao phần prompt
- [X] File được lưu đúng tên `prompt_templates.md`.
- [X] File nằm tại thư mục gốc repository.
- [X] Markdown hiển thị đúng, không lỗi code block hoặc tiêu đề.
- [X] Đã thử ít nhất một prompt với tài liệu/code thực tế.
- [X] Đã ghi lần sử dụng prompt vào `PROMPT_LOG.md`.
- [X] Đã cập nhật trạng thái công việc trong checklist.

---

## B. PHẦN CODE 6 CHAPTER 

### B1. Đọc và xác minh tài liệu
- [X] Đã mở đúng tài liệu PDF Chapter 6.
- [X] Đã xác định tên chương và các đề mục thực tế trong tài liệu.
- [X] Đã ghi lại định nghĩa, ký hiệu, công thức và điều kiện áp dụng.
- [X] Đã xác định ví dụ/bài tập trong tài liệu có thể dùng minh họa.
- [X] Đã phân biệt nội dung giáo trình với phần nhóm tự mở rộng.
- [X] Những nội dung PDF không đọc được hoặc chưa rõ đã được đánh dấu để xác minh.

### B2. Đặc tả `specs.md`
- [X] Có mục tiêu và phạm vi Chapter 6.
- [X] Mỗi chức năng có mô tả và cơ sở lý thuyết.
- [X] Công thức và ý nghĩa ký hiệu được trình bày chính xác.
- [X] Có mô tả đầu vào, kiểu dữ liệu và điều kiện hợp lệ.
- [X] Có mô tả đầu ra và kiểu dữ liệu trả về.
- [X] Có mô tả cách xử lý dữ liệu không hợp lệ/trường hợp biên.
- [X] Có ví dụ minh họa.
- [X] Có tiêu chí nghiệm thu cho từng chức năng.
- [X] Đặc tả khớp với nội dung giáo trình và code thực tế.

### B3. Lập trình
- [X] Đã thống nhất cấu trúc thư mục 6 Chapter với nhóm.
- [X] Code được chia thành module theo chức năng.
- [X] Tên hàm, biến và tham số rõ ràng.
- [X] Có docstring/chú thích cho các hàm quan trọng.
- [X] Công thức được cài đặt đúng và có kiểm tra điều kiện áp dụng.
- [X] Có kiểm tra kiểu dữ liệu, kích thước và giá trị đầu vào.
- [X] Có xử lý trường hợp dữ liệu rỗng hoặc không hợp lệ khi phù hợp.
- [X] Có thông báo lỗi dễ hiểu.
- [X] Có chương trình demo hoặc ví dụ chạy.
- [X] Không sửa hoặc làm ảnh hưởng code của chapter khác.

### B4. Kiểm thử
- [X] Có file test cho các chức năng Chapter 6.
- [X] Có test cho trường hợp đầu vào thông thường.
- [X] Có test cho trường hợp biên.
- [X] Có test cho đầu vào không hợp lệ.
- [X] Kết quả mong đợi được tính/đối chiếu độc lập.
- [X] Test kiểm tra cả giá trị trả về và exception khi cần.
- [X] Đã chạy lệnh `pytest`.
- [X] Đã xử lý các test fail hoặc ghi rõ lỗi còn tồn tại.
- [X] Không ghi số lượng test pass nếu chưa có kết quả chạy thực tế.

### B5. Đặc tả kỹ thuật `spec.md`
- [X] Phạm vi – chapter này làm phần nào của giáo trình
- Từng chức năng / hàm
- [X] Mục đích
- [X] Công thức toán (theo PDF)
- [X] Input: kiểu dữ liệu, điều kiện hợp lệ
- [X] Output: kiểu trả về
- [X] Ngoại lệ (lỗi khi data sai)
- [X] Ví dụ ngắn
- [X] Tiêu chí nghiệm thu – khi nào coi là đúng (test phải khớp)
- [X] Phân biệt nội dung lấy từ giáo trình vs phần nhóm tự mở rộng
---

## C. KIỂM TRA CHUNG TRƯỚC KHI NỘP

- [X] `prompt_templates.md` nằm đúng vị trí.
- [X] `checklist.md` nằm đúng vị trí.
- [X] Thư mục Chapter 6 nằm đúng vị trí trong `chapters/`.
- [X] `requirements.txt` đã cập nhật đủ thư viện cần thiết, không xóa phụ thuộc của thành viên khác.
- [X] `README.md` có hướng dẫn cài đặt và chạy phù hợp với repository.
- [X] `PROMPT_LOG.md` ghi lại quá trình sử dụng AI.
- [X] Không commit file cache, file tạm hoặc thông tin bí mật.
- [X] Đã chạy lại chương trình và test từ cấu trúc repository chung.
- [X] Đã kiểm tra trạng thái Git và xem lại các file thay đổi trước khi commit.
- [X] Đã bàn giao cho nhóm và cập nhật tiến độ.

---

## D. THEO DÕI TIẾN ĐỘ

| Hạng mục | Người phụ trách | Trạng thái | Ghi chú |
|---|---|---|---|
| Chapter 1 | [Nguyễn Đinh Hoàng Tới] | X | |
| chapter 2 | [Nguyễn Đinh Hoàng Tới] | X | |
| Chapter 3 | [Điền tên] | X | |
| Chapter 4 | [Điền tên] | X | |
| Chapter 5 | [Lê Văn Nhựt] | X | |
| Chapter 6 | [LÊ MINH KHÔI] | X | |
| Prompt_templates.md | [LÊ MINH KHÔI] | X | |
| checklist.md | [LƯƠNG GIA KHÁNH]  | X | |
| RULES.md  |     Nguyễn Đinh Hoàng Tới       | X | |
| risks.md  |    Nguyễn Đinh Hoàng Tới        | X | |
| requirements.txt | Lê Văn Nhựt    | X | |
| flow |                 | X | |
**Quy ước trạng thái:** `Chưa bắt đầu` / `Đang thực hiện` / `Chờ kiểm tra` / `Hoàn thành`.

