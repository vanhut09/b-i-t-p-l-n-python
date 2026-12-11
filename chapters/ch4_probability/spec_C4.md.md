# SPEC.md - Đặc tả kỹ thuật Chapter 4: Xác suất trong Machine Learning

Tài liệu này quy định đặc tả kỹ thuật cho các module thuộc **Chương 4: Những nội dung cần thiết về xác suất** (tài liệu `Math_for_ML_chapter3,4.pdf`).

> **Quy ước phân loại nguồn gốc trong tài liệu:**
> * **(A) Giáo trình:** Công thức, định nghĩa, điều kiện toán học trích xuất trực tiếp từ PDF Chapter 4.
> * **(B) Quyết định triển khai của nhóm:** Quy ước kiểu dữ liệu, cấu trúc hàm, xử lý biên và các biện pháp phòng ngừa rủi ro từ `risks.md`.
> * **(C) Nội dung cần xác nhận:** Các điểm chưa có code thực tế hoặc cần nhóm chốt phương án triển khai.

---

## 1. Quy chuẩn chung toàn Module (B)

* **Phiên bản môi trường:** Python $\ge 3.9$, NumPy $\ge 1.24$, SciPy $\ge 1.10$ (chỉ dùng SciPy trong file test làm Oracle đối chiếu).
* **Kiểm soát chiều & Broadcasting (Rủi ro 1):** Mọi tham số vector/ma trận phải được ép kiểu `np.asarray(..., dtype=np.float64)` và kiểm tra `ndim`, `shape` ngay đầu hàm.
* **Tính bất biến dữ liệu (Rủi ro 6):** Các hàm biến đổi mảng bắt buộc dùng `copy=True` ở dòng đầu tiên, không làm thay đổi dữ liệu gốc của người gọi.
* **Ổn định số học (Rủi ro 2):** Sử dụng hằng số dung sai `TOL = 1e-12` khi so sánh số thực dấu phẩy động.

---

## 2. Đặc tả chi tiết các chức năng

### 2.1. Module `bayes_inference.py` – Suy diễn Bayes rời rạc

1. **Tên & Mục đích:** `bayes_update(prior, likelihood)` – Tính xác suất hậu nghiệm (posterior) của hệ đầy đủ các biến cố khi quan sát được biến cố $A$.
2. **Cơ sở lý thuyết (A):**
   $$P(A_k|A) = \frac{P(A_k) \cdot P(A|A_k)}{\sum_{j=1}^{m} P(A_j) \cdot P(A|A_j)}, \quad \forall k = 1, \dots, m$$
3. **Ký hiệu & Điều kiện áp dụng (A):**
   * $P(A_k)$ (`prior`): Xác suất tiên nghiệm của biến cố $A_k$, thỏa $P(A_k) \ge 0$ và $\sum_{k=1}^m P(A_k) = 1$.
   * $P(A|A_k)$ (`likelihood`): Xác suất có điều kiện của $A$ khi $A_k$ xảy ra, thỏa $0 \le P(A|A_k) \le 1$.
   * Điều kiện mẫu số: Xác suất toàn phần $P(A) = \sum_{j=1}^m P(A_j)P(A|A_j) > 0$.
4. **Tham số đầu vào (B):**
   * `prior`: `np.ndarray` 1D, `shape=(m,)`, `dtype=float64`.
   * `likelihood`: `np.ndarray` 1D, `shape=(m,)`, `dtype=float64`.
5. **Kết quả trả về (B):**
   * `posterior`: `np.ndarray` 1D, `shape=(m,)`, `dtype=float64`, tổng các phần tử bằng `1.0`.
6. **Xử lý đầu vào không hợp lệ (B):**
   * `ValueError`: Nếu `prior.ndim != 1`, `prior.shape != likelihood.shape`, phần tử nằm ngoài $[0, 1]$, `abs(np.sum(prior) - 1.0) > 1e-9`, hoặc xác suất toàn phần $P(A) \le 10^{-12}$.
7. **Ví dụ Input – Output (Đối chiếu Ví dụ 2, trang 24) (A):**
   * *Bài toán:* 3 phân xưởng tỷ lệ sản lượng $4:5:4$, tỷ lệ loại 1 là $0.6, 0.7, 0.75$. Chọn 1 sản phẩm gặp **không đạt loại 1**.
   * *Input:* `prior = [4/13, 5/13, 4/13]`, `likelihood = [0.4, 0.3, 0.25]`.
   * *Output:* `posterior = [1.6/4.1, 1.5/4.1, 1.0/4.1]` $\approx$ `[0.3902439, 0.36585366, 0.24390244]`.
8. **Tiêu chí nghiệm thu & Test:** `test_bayes_update_example2()`, `test_bayes_invalid_prior()`, `test_bayes_zero_evidence()`.

---

### 2.2. Module `discrete_distributions.py` – Các phân phối rời rạc

1. **Tên & Mục đích:**
   * `binomial_pmf(k, n, p)`: Tính xác suất $P(X = k)$ của phân phối Nhị thức $B(n, p)$.
   * `poisson_pmf(k, lam)`: Tính xác suất $P(X = k)$ của phân phối Poisson $P_\lambda$.
2. **Cơ sở lý thuyết (A):**
   * **Nhị thức:** $P(X = k) = C_n^k p^k (1-p)^{n-k}$, với $E[X] = np$, $Var(X) = np(1-p)$.
   * **Poisson:** $P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}$, với $E[X] = Var(X) = \lambda$.
3. **Ký hiệu & Điều kiện áp dụng (A):**
   * $n \in \mathbb{N}^*$, $p \in (0, 1]$ (giáo trình ghi $p > 0$, thực tế $p \in [0, 1]$), $k \in \{0, 1, \dots, n\}$.
   * $\lambda > 0$, $k \in \mathbb{N} = \{0, 1, 2, \dots\}$.
4. **Tham số đầu vào (B):**
   * `k`: `int` (hoặc `np.ndarray` số nguyên không âm).
   * `n`: `int` ($n \ge 1$); `p`: `float` ($0 \le p \le 1$); `lam`: `float` ($\lambda > 0$).
5. **Kết quả trả về (B):** `float` (hoặc `np.ndarray` `float64`) nằm trong $[0, 1]$.
6. **Xử lý đầu vào không hợp lệ & Ổn định số học (B):**
   * `ValueError`: Nếu `n < 1`, `p < 0` hoặc `p > 1`, `lam <= 0`, hoặc `k` không nguyên / ngoài miền giá trị.
   * **Rủi ro 2 (Tràn số giai thừa):** Với $n$ hoặc $k$ lớn, không tính trực tiếp $n!$ hay $k!$ mà tính trong không gian logarit (`math.lgamma`) rồi lấy `np.exp(...)`.
7. **Ví dụ Input – Output (Đối chiếu Ví dụ 7, trang 31) (A):**
   * *Input:* Tính $P(X \ge 4)$ với $n = 5, p = 0.6 \Rightarrow$ `binomial_pmf(4, 5, 0.6) + binomial_pmf(5, 5, 0.6)`.
   * *Output:* $0.2592 + 0.07776 = 0.33696$.
8. **Tiêu chí nghiệm thu & Test:** Đối chiếu trực tiếp với `scipy.stats.binom.pmf` và `scipy.stats.poisson.pmf` (sai số tuyệt đối $< 10^{-12}$).

---

### 2.3. Module `continuous_distributions.py` – Phân phối Chuẩn 1D và $n$ chiều

1. **Tên & Mục đích:**
   * `normal_pdf(x, mu, sigma)`: Hàm mật độ xác suất phân phối chuẩn $N(\mu, \sigma^2)$.
   * `multivariate_normal_pdf(x, mu, cov)`: Hàm mật độ xác suất phân phối chuẩn $n$ chiều $N(\mu, \Sigma)$.
2. **Cơ sở lý thuyết (A):**
   * **Chuẩn 1D:** $f(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$.
   * **Chuẩn $n$ chiều:** $f(x) = \frac{1}{(2\pi)^{n/2}|\Sigma|^{1/2}} \exp\left\{-\frac{1}{2}(x-\mu)^T \Sigma^{-1} (x-\mu)\right\}$. *(Lưu ý: Trang 45 PDF in thiếu dấu trừ ở số mũ $\exp\{\frac{1}{2}\dots\}$, đặc tả này chuẩn hóa lại thành $-\frac{1}{2}$ theo đúng định nghĩa toán học).*
3. **Ký hiệu & Điều kiện áp dụng (A):**
   * $\mu \in \mathbb{R}$ (1D) hoặc $\mu \in \mathbb{R}^n$ ($n$ chiều).
   * $\sigma > 0$ (1D); $\Sigma \in \mathbb{R}^{n \times n}$ là ma trận hiệp phương sai đối xứng, xác định dương ($\det(\Sigma) > 0$).
4. **Tham số đầu vào (B):**
   * 1D: `x` (`float` hoặc `ndarray`), `mu` (`float`), `sigma` (`float`).
   * $n$ chiều: `x` (`ndarray`, `shape=(n,)`), `mu` (`ndarray`, `shape=(n,)`), `cov` (`ndarray`, `shape=(n, n)`).
5. **Kết quả trả về (B):** `float` (hoặc `ndarray` cùng `shape` với `x` ở bản 1D).
6. **Xử lý đầu vào không hợp lệ & Ổn định số học (B):**
   * `ValueError`: Nếu `sigma <= 0`, `cov` không phải ma trận vuông 2D, `cov` không đối xứng (`not np.allclose(cov, cov.T, atol=1e-12)`), hoặc `cov` không xác định dương.
   * **Rủi ro 2 & 4 (Tránh `inv` trực tiếp):** Dùng phân rã Cholesky $L L^T = \Sigma$ (`np.linalg.cholesky(cov)`). Nếu Cholesky thất bại (`LinAlgError`), ném `ValueError("Ma trận hiệp phương sai không xác định dương")`. Tính $\log|\Sigma| = 2\sum \log(L_{ii})$ và giải $L y = (x - \mu)$ để tính $(x-\mu)^T \Sigma^{-1}(x-\mu) = \|y\|_2^2$.
7. **Ví dụ Input – Output:**
   * *Input:* `x = np.array([0.0, 0.0])`, `mu = np.array([0.0, 0.0])`, `cov = np.eye(2)`.
   * *Output:* $\frac{1}{2\pi} \approx 0.15915494309189535$.
8. **Tiêu chí nghiệm thu & Test:** Đối chiếu với `scipy.stats.norm.pdf` và `scipy.stats.multivariate_normal.pdf`; test trường hợp ma trận suy biến.

---

### 2.4. Module `statistics_vector.py` – Đặc trưng mẫu của Véc tơ ngẫu nhiên

1. **Tên & Mục đích:**
   * `sample_mean_vector(X)`: Tính véc tơ kỳ vọng mẫu $\bar{X}$.
   * `sample_covariance_matrix(X, ddof=1)`: Tính ma trận hiệp phương sai mẫu $\Sigma$.
   * `sample_correlation_matrix(X)`: Tính ma trận tương quan mẫu $R$.
2. **Cơ sở lý thuyết (A):**
   * Hiệp phương sai: $Cov(X_i, X_j) = E[(X_i - EX_i)(X_j - EX_j)]$.
   * Hệ số tương quan: $\rho(X_i, X_j) = \frac{Cov(X_i, X_j)}{\sqrt{Var(X_i)}\sqrt{Var(X_j)}}$.
3. **Ký hiệu & Điều kiện áp dụng (A & B):**
   * Ma trận dữ liệu $X \in \mathbb{R}^{N \times d}$ gồm $N$ quan sát (hàng) và $d$ biến/đặc trưng (cột).
   * Để tính phương sai/hiệp phương sai mẫu hiệu chỉnh (`ddof=1`), cần $N \ge 2$.
   * Để tính ma trận tương quan $R$, phương sai của từng biến phải dương ($Var(X_i) > 10^{-12}$).
4. **Tham số đầu vào (B):**
   * `X`: `np.ndarray` 2D, `shape=(N, d)`, `dtype=float64`.
   * `ddof`: `int`, mặc định `ddof=1` (khắc phục **Rủi ro 7**).
5. **Kết quả trả về (B):**
   * `sample_mean_vector`: `np.ndarray` 1D, `shape=(d,)`.
   * `sample_covariance_matrix`: `np.ndarray` 2D đối xứng, `shape=(d, d)`.
   * `sample_correlation_matrix`: `np.ndarray` 2D đối xứng, `shape=(d, d)`, đường chéo chính bằng `1.0`, các phần tử thuộc $[-1, 1]$.
6. **Xử lý đầu vào không hợp lệ (B):**
   * Tạo bản sao `X = np.array(X, dtype=np.float64, copy=True)` (**Rủi ro 6**).
   * `ValueError`: Nếu `X.ndim != 2`, `X.shape[0] <= ddof`, chứa `NaN`/`Inf`, hoặc có cột hằng số ($Var(X_i) \le 10^{-12}$) khi tính ma trận tương quan.
7. **Ví dụ Input – Output:**
   * *Input:* `X = np.array([[1.0, 2.0], [2.0, 4.0], [3.0, 6.0]])`.
   * *Output:* `mean = [2.0, 4.0]`, `cov = [[1.0, 2.0], [2.0, 4.0]]`, `corr = [[1.0, 1.0], [1.0, 1.0]]`.
8. **Tiêu chí nghiệm thu & Test:** Đối chiếu với `np.mean(X, axis=0)`, `np.cov(X, rowvar=False, ddof=1)`, `np.corrcoef(X, rowvar=False)`; test bất biến mảng gốc `X`.

---

### 2.5. Module `portfolio_optimization.py` – Tối ưu danh mục đầu tư 2 tài sản

1. **Tên & Mục đích:** `optimize_two_asset_portfolio(x_vals, y_vals, joint_probs)` – Tính kỳ vọng, độ lệch chuẩn từng tài sản và tìm tỷ trọng vốn $s \in [0, 1]$ phân bổ vào tài sản $X$ (và $1-s$ vào $Y$) để cực tiểu hóa phương sai danh mục $Var(sX + (1-s)Y)$.
2. **Cơ sở lý thuyết (A – Ví dụ 16, trang 48-49):**
   * $E[sX + (1-s)Y] = s E[X] + (1-s) E[Y]$.
   * $Var(sX + (1-s)Y) = s^2 Var(X) + (1-s)^2 Var(Y) + 2s(1-s)Cov(X, Y)$.
   * Đạo hàm bậc nhất theo $s$ bằng $0$ cho điểm cực trị không ràng buộc:
     $$s^* = \frac{Var(Y) - Cov(X, Y)}{Var(X) + Var(Y) - 2Cov(X, Y)}$$
   * Chiếu lên đoạn $[0, 1]$: $s_{\text{opt}} = \text{clip}(s^*, 0.0, 1.0)$.
3. **Ký hiệu & Điều kiện áp dụng (A & B):**
   * $x_{\text{vals}} \in \mathbb{R}^m$, $y_{\text{vals}} \in \mathbb{R}^n$: các giá trị lãi suất có thể của $X$ và $Y$.
   * $P = (p_{ij})_{m \times n}$: bảng phân phối xác suất đồng thời, $p_{ij} \ge 0$ và $\sum_{i,j} p_{ij} = 1$.
4. **Tham số đầu vào (B):**
   * `x_vals`: `np.ndarray` 1D, `shape=(m,)`.
   * `y_vals`: `np.ndarray` 1D, `shape=(n,)`.
   * `joint_probs`: `np.ndarray` 2D, `shape=(m, n)`.
5. **Kết quả trả về (B):** `dict` chứa các khóa:
   * `"expected_x"`: `float`, `"std_x"`: `float`
   * `"expected_y"`: `float`, `"std_y"`: `float`
   * `"cov_xy"`: `float`
   * `"optimal_s"`: `float` ($\in [0, 1]$)
   * `"min_variance"`: `float`
6. **Xử lý đầu vào không hợp lệ (B):**
   * `ValueError`: Nếu kích thước `joint_probs` không khớp `(len(x_vals), len(y_vals))`, có xác suất âm, hoặc tổng xác suất sai khác `1.0` quá `1e-9`.
   * Nếu mẫu số $Var(X) + Var(Y) - 2Cov(X, Y) \le 10^{-12}$ (hai tài sản biến động đồng nhất hoàn toàn), so sánh trực tiếp phương sai tại hai biên $s=0$ và $s=1$.
7. **Ví dụ Input – Output (Đối chiếu Ví dụ 16, trang 48-49) (A):**
   * *Input:*
     * `x_vals = [-10, 0, 10, 20]`, `y_vals = [6, 8, 10]`
     * `joint_probs = [[0, 0, 0.1], [0, 0.1, 0.1], [0.1, 0.3, 0], [0.1, 0.2, 0]]`
   * *Output:*
     * `expected_x = 9.0`, `std_x` $= \sqrt{89} \approx 9.433981$
     * `expected_y = 8.0`, `std_y` $= \sqrt{1.6} \approx 1.264911$ *(Lưu ý: PDF trang 49 in nhầm `se(Y) = 24,3311` do tính nhầm $EY^2$; giá trị đúng toán học là $\sqrt{65.6 - 64} = \sqrt{1.6} \approx 1.2649$)*
     * `cov_xy` $= 64 - 9 \times 8 = -8.0$
     * `optimal_s` $= \frac{1.6 - (-8.0)}{89 + 1.6 - 2(-8.0)} = \frac{9.6}{106.6} = \frac{48}{533} \approx 0.090056285$
     * `min_variance` $\approx 0.73545966$
8. **Tiêu chí nghiệm thu & Test:** `test_portfolio_example16()`, `test_portfolio_boundary_weights()`.

---

## 3. Các nội dung cần nhóm xác nhận trước khi viết code (C)

1. **Cấu trúc thư mục lưu trữ:** Các file code trên sẽ đặt tại `src/chapter4/` và test tại `tests/chapter4/` hay đặt phẳng trong `src/`?
2. **Danh sách từ khóa cấm (`RULES.md`):** Đối với Chapter 4, nhóm có cấm dùng `np.cov`, `np.corrcoef` hay `math.comb` trong code chính (để bắt buộc tự cài đặt từ công thức định nghĩa) hay được phép dùng NumPy cơ bản?
3. **Phạm vi bổ sung:** Có cần cài đặt thêm các phân phối khác trong mục 4.3 (như Siêu bội `H(n,M,N)`, Đa thức, Beta, Dirichlet) hoặc hàm kiểm chứng bất đẳng thức Markov/Chebyshev không?