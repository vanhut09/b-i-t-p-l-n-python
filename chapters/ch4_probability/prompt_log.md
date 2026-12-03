# PROMPT_LOG.md - Nhật ký tương tác AI

## Mục: Phân tích và Triển khai Chapter 4 (Xác suất & Thống kê)

- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** Thành viên nhóm
- **Chapter / Phần công việc:** Chapter 4 - Những nội dung cần thiết về xác suất
- **Mục tiêu sử dụng prompt:** Phân tích tài liệu PDF Chapter 4, lập bản phân tích yêu cầu toán học & kiểm soát rủi ro trước khi lập trình.
- **Prompt đã sử dụng:** 
  - Prompt 01 (Đọc và phân tích tài liệu chapter)
  - Prompt 02 (Phân tích yêu cầu trước khi lập trình)

### File được tạo / thay đổi
- `PROMPT_LOG.md` (Tạo mới / Bổ sung nhật ký)
- `specs.md` (Dự kiến tạo ở bước tiếp theo)

### Tóm tắt kết quả AI đề xuất
1. **Phân tích lý thuyết Chapter 4:**
   - Hệ thống hóa các khái niệm xác suất, công thức Bayes, xác suất có điều kiện.
   - Tổng hợp 11 mô hình phân phối xác suất quan trọng (Nhị thức, Poisson, Categorical, Chuẩn 1D & Đa chiều, Beta, Dirichlet, Student, $\chi^2$, etc.).
   - Liệt kê các bất đẳng thức cốt lõi: Markov, Chebyshev, Chernoff, Jensen.
   - Phân tích véc tơ ngẫu nhiên, kỳ vọng, ma trận hiệp phương sai $\Sigma$ và bài toán tối ưu danh mục đầu tư (Ví dụ 16).

2. **Kế hoạch triển khai & Kiểm soát rủi ro (đối chiếu `risks.md`):**
   - Xác định 5 module chính cần lập trình: `discrete_distributions.py`, `continuous_distributions.py`, `statistics_vector.py`, `bayes_inference.py`, `portfolio_optimization.py`.
   - Áp dụng các biện pháp phòng ngừa rủi ro Vibe Coding:
     - **Rủi ro 1 & 6:** Kiểm tra `shape`, ép kiểu `np.float64` và dùng `copy=True` tránh in-place mutation.
     - **Rủi ro 2 & 8:** Dùng `slogdet` / Cholesky thay cho `np.linalg.inv` khi tính xác suất chuẩn đa chiều để đảm bảo ổn định số học.
     - **Rủi ro 7:** Bắt buộc thiết lập `ddof=1` cho hiệp phương sai mẫu hiệu chỉnh.
   - Xây dựng ma trận Pytest oracle đối chiếu với `scipy.stats` và đáp án Ví dụ 16 ($s = 48/533$).

### Trạng thái
- [x] **Đã xác minh (Verified):** Phân tích lý thuyết khớp hoàn toàn với nội dung PDF `Math_for_ML_chapter3,4.pdf`.
- [ ] **Cần kiểm tra (Pending):** Chờ duyệt để tiến hành sinh file `specs.md` và mã nguồn các module Python.