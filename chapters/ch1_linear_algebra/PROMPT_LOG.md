# PROMPT_LOG.md - Nhật ký tương tác AI

## Mục: Phân tích và Triển khai Chapter 1 (Ma trận – Định thức)

- **Ngày thực hiện:** 11/12/2026
- **Người thực hiện:** Thành viên nhóm
- **Chapter / Phần công việc:** Chapter 1 - Ma trận, Định thức, Hạng và Nghịch đảo Gauss–Jordan
- **Mục tiêu sử dụng prompt:** Đặc tả bài toán, phân tích độ phức tạp thuật toán, thiết kế bộ kiểm thử độc lập (Oracle) và cài đặt các phép toán ma trận từ đầu bằng NumPy cơ bản.
- **Prompt đã sử dụng:**
  - Prompt 01 (Phân tích lý thuyết & Lập đặc tả `spec.md` cho Chương 1)
  - Prompt 02 (Sinh mã các phép toán cơ bản: `transpose`, `mat_mul`, `mat_pow`, `identify_matrix_types`)
  - Prompt 03 (Sinh mã định thức `det_laplace`, `det_gauss` và hạng ma trận `matrix_rank`)
  - Prompt 04 (Sinh mã nghịch đảo `inverse_gauss_jordan` — *AI mắc lỗi thiếu partial pivoting*)
  - Prompt 05 (Gỡ lỗi `inverse_gauss_jordan` & Cài đặt ứng dụng ML Hồi quy tuyến tính qua phương trình chuẩn)

### File được tạo / thay đổi

- `chapters/ch1_linear_algebra/spec.md` (Đặc tả chi tiết đầu vào/đầu ra, điều kiện biên và Oracle)
- `chapters/ch1_linear_algebra/src/ch1.py` (Mã nguồn cài đặt từ đầu không dùng hàm giải sẵn)
- `chapters/ch1_linear_algebra/tests/test_ch1.py` (Bộ kiểm thử tự động `pytest` đối chiếu `NumPy`)
- `chapters/ch1_linear_algebra/prompt_log.md` (Nhật ký tương tác AI)
- `chapters/ch1_linear_algebra/analysis.md` (Báo cáo phân tích & trả lời câu hỏi phản biện)

### Tóm tắt kết quả AI đề xuất & Quá trình kiểm soát

1. **Phân tích lý thuyết & Thuật toán Chapter 1:**
   - Hệ thống hóa các phép toán ma trận theo định nghĩa đại số ($C_{ij} = \sum_k A_{ik}B_{kj}$), lũy thừa nhị phân $O(\log k)$ và nhận dạng 7 tính chất ma trận (bậc thang, tam giác, chéo, đối xứng, Hermitian).
   - So sánh trực tiếp hai thuật toán tính định thức: khai triển Laplace đệ quy $O(n!)$ và khử Gauss về dạng tam giác trên $O(n^3)$.
   - Áp dụng thuật toán biến đổi ma trận bổ sung $(A \mid I) \to (I \mid A^{-1})$ để giải phương trình chuẩn $(X^T X)w = X^T y$ trong bài toán Hồi quy tuyến tính.

2. **Kế hoạch triển khai & Kiểm soát rủi ro (đối chiếu `risks.md`):**
   - **Rủi ro 1 & 6 (Nhầm chiều & In-place mutation):** Kiểm tra chặt chẽ `ndim == 2`, kích thước khớp khi nhân ma trận và luôn khởi tạo bản sao `np.array(A, dtype=float, copy=True)` trước khi biến đổi hàng.
   - **Rủi ro 2 (Ổn định số học - Lỗi AI phát hiện tại Prompt 04):** Ở lần sinh mã đầu tiên, AI chia trực tiếp cho phần tử đường chéo `aug[col, col]` và dùng điều kiện `== 0`, gây lỗi `ZeroDivisionError` với ma trận hoán vị `[[0, 1], [1, 0]]`. Nhóm đã prompt yêu cầu bổ sung **partial pivoting** (chọn phần tử trục có trị tuyệt đối lớn nhất theo cột) và dùng ngưỡng `tol = 1e-12`.
   - **Rủi ro 4 & 5 (Cấm hàm tắt & Oracle độc lập):** Rà soát loại bỏ hoàn toàn `@`, `np.dot`, `np.linalg.inv`, `np.linalg.det` trong `src/ch1.py`; xây dựng bộ `pytest` đối chiếu độc lập với `np.linalg.inv`, `np.linalg.det`, `np.linalg.lstsq` và tính chất $A \cdot A^{-1} = I$.

### Trạng thái

- [x] **Đã xác minh (Verified):** Toàn bộ hàm cài đặt khớp hoàn toàn với Oracle `NumPy` (sai số $< 10^{-12}$), xử lý đúng ma trận suy biến và ma trận cần hoán vị hàng.
- [x] **Hoàn tất (Completed):** Đã lưu đầy đủ `spec.md`, `src/ch1.py`, `tests/test_ch1.py` và `analysis.md`.
