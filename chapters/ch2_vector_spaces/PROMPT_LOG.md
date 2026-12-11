# PROMPT_LOG.md - Nhật ký tương tác AI

## Mục: Phân tích và Triển khai Chapter 2 (Không gian vector & Ánh xạ tuyến tính)

- **Ngày thực hiện:** 5/12/2026
- **Người thực hiện:** Thành viên nhóm
- **Chapter / Phần công việc:** Chapter 2 - Độc lập tuyến tính, Cơ sở, Gram–Schmidt, Ánh xạ tuyến tính, Chéo hóa & Cholesky
- **Mục tiêu sử dụng prompt:** Chuyển hóa các khái niệm không gian vector thành thuật toán ma trận bậc thang rút gọn (RREF), trực chuẩn hóa, chéo hóa trực giao Jacobi và ứng dụng giảm chiều dữ liệu PCA từ đầu.
- **Prompt đã sử dụng:**
  - Prompt 01 (Thiết kế cấu trúc module `src/ch2.py` tái sử dụng hàm của Chương 1)
  - Prompt 02 (Sinh mã RREF, kiểm tra độc lập tuyến tính, trích cơ sở và chuẩn vector/Frobenius)
  - Prompt 03 (Sinh mã đổi cơ sở $P_{B \to S}$ — *AI mắc lỗi ghép ngược ma trận*)
  - Prompt 04 (Gỡ lỗi đổi cơ sở & Sinh mã Gram–Schmidt, phân tích $\text{Im}(f)$, $\text{Ker}(f)$)
  - Prompt 05 (Sinh mã chéo hóa trực giao Jacobi, tiêu chuẩn Sylvester, Cholesky & bài ứng dụng PCA)

### File được tạo / thay đổi

- `chapters/ch2_vector_spaces/spec.md` (Đặc tả toán học và bài toán PCA ứng dụng)
- `chapters/ch2_vector_spaces/src/ch2.py` (Mã nguồn cài đặt thuật toán không gian vector & PCA)
- `chapters/ch2_vector_spaces/tests/test_ch2.py` (Bộ kiểm thử `pytest` đối chiếu `NumPy`)
- `chapters/ch2_vector_spaces/prompt_log.md` (Nhật ký tương tác AI)
- `chapters/ch2_vector_spaces/analysis.md` (Báo cáo phân tích & trả lời câu hỏi phản biện)

### Tóm tắt kết quả AI đề xuất & Quá trình kiểm soát

1. **Phân tích lý thuyết & Thuật toán Chapter 2:**
   - Xây dựng hàm lõi `_rref` để giải quyết đồng bộ 3 bài toán: kiểm tra độc lập tuyến tính, trích cơ sở từ hệ sinh, và tìm cơ sở cho không gian ảnh $\text{Im}(f)$ cùng hạt nhân $\text{Ker}(f)$ thỏa mãn định lý số chiều $\dim \text{Im}(f) + \dim \text{Ker}(f) = n$.
   - Cài đặt thuật toán trực chuẩn hóa Gram–Schmidt, phép quay Jacobi chéo hóa trực giao ma trận đối xứng thực $P^T A P = D$, và khai triển Cholesky $A = L L^T$ sau khi kiểm tra tiêu chuẩn Sylvester.
   - Tích hợp thành quy trình **PCA từ đầu**: chuẩn hóa dữ liệu về trung bình 0, lập ma trận hiệp phương sai $\Sigma$, tìm $k$ vector riêng ứng với trị riêng lớn nhất để chiếu dữ liệu.

2. **Kế hoạch triển khai & Kiểm soát rủi ro (đối chiếu `risks.md`):**
   - **Rủi ro 3 (Sai chiều biến đổi toán học - Lỗi AI phát hiện tại Prompt 03):** Khi tính ma trận chuyển cơ sở $P_{B \to S}$ sao cho $[u]_B = P_{B \to S}[u]_S$, AI đã ghép nhầm `(S | B)` tạo ra $S^{-1}B$. Nhóm đã kiểm tra bằng đẳng thức tọa độ $B[u]_B = S[u]_S$ và yêu cầu AI sửa lại phép ghép `(B | S)` để thu được $B^{-1}S$.
   - **Rủi ro 2 & 6 (Ổn định số học & Bất biến dữ liệu):** Đảm bảo kiểm tra tính đối xứng xác định dương bằng tiêu chuẩn Sylvester ($\Delta_k > \text{tol}$) trước khi chạy Cholesky để tránh căn bậc hai số âm; sao chép dữ liệu đầu vào trước khi khử RREF.
   - **Rủi ro 5 (Oracle kiểm chứng):** Đối chiếu kết quả Gram–Schmidt qua điều kiện $Q^T Q = I$, đối chiếu trị riêng và tọa độ chiếu PCA với `np.linalg.eigh` (so sánh trị tuyệt đối để tránh sai khác dấu vector riêng).

### Trạng thái

- [x] **Đã xác minh (Verified):** Toàn bộ các hàm không gian vector, chéo hóa Jacobi, Cholesky và PCA đều vượt qua `pytest` với sai số $< 10^{-8}$.
- [x] **Hoàn tất (Completed):** Đã hoàn thiện đồng bộ đầy đủ 5 tài liệu của Chương 2 trên GitHub.
