# SPECS.md – ĐẶC TẢ KỸ THUẬT CHAPTER 5: MỘT SỐ VẤN ĐỀ VỀ TỐI ƯU HÓA

**Tài liệu căn cứ:** `Math_for_ML_chapter5,6.pdf` (Chương 5, trang 2–15) và bảng phân công công việc của nhóm.  
**Phạm vi triển khai:** Tập lồi, hàm lồi, quy hoạch tuyến tính (LP), quy hoạch toàn phương (QP), thuật toán Gradient Descent (GD) và phương pháp Newton. *(Mục 5.3.3c Quy hoạch hình học nằm ngoài phạm vi triển khai).*

---

## 1. QUY ƯỚC PHÂN LOẠI NỘI DUNG

Để đảm bảo tính minh bạch giữa giáo trình và phần lập trình, toàn bộ đặc tả dưới đây phân tách rõ 3 nguồn thông tin:
* **(A) Nội dung được giáo trình nêu:** Các định nghĩa, ký hiệu, công thức, điều kiện áp dụng và ví dụ có trực tiếp trong tài liệu PDF Chương 5.
* **(B) Quyết định triển khai của nhóm:** Cấu trúc hàm Python, kiểu dữ liệu, thư viện tính toán (`NumPy`, `CVXOPT`/`SciPy`), sai số số học (`tol`), cách xử lý ngoại lệ và công thức cập nhật chi tiết cho GD/Newton (do PDF chỉ nêu tên).
* **(C) Nội dung còn cần xác nhận:** Các điểm chưa rõ/sai khác trong PDF hoặc quy chuẩn giao diện chung cần nhóm thống nhất trước khi nghiệm thu cuối cùng.

---

## 2. ĐẶC TẢ CHI TIẾT CÁC CHỨC NĂNG

---

### Nhóm chức năng 1: Tập lồi (`convexity.py`)

#### 1.1. `convex_combination_two_points(x, y, lam)`
* **Mục đích:** Tính một điểm thuộc đoạn thẳng nối hai điểm $x, y \in \mathbb{R}^n$.
* **Cơ sở lý thuyết & Công thức (A):**
  $$z = \lambda x + (1 - \lambda)y$$
* **Giải thích ký hiệu & Điều kiện áp dụng (A):**
  * $x, y \in \mathbb{R}^n$: hai điểm bất kỳ trong không gian thực $n$ chiều.
  * $\lambda \in [0, 1]$: hệ số tổ hợp lồi vô hướng.
* **Tham số đầu vào (B):**
  * `x`, `y`: `Sequence[float]` hoặc `np.ndarray` 1 chiều kích thước `(n,)`, $n \ge 1$, hữu hạn.
  * `lam`: `float` thỏa mãn $0 \le \lambda \le 1$.
* **Kết quả trả về (B):** `np.ndarray` 1 chiều kích thước `(n,)` kiểu `float64` biểu diễn điểm $z$.
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu `x` hoặc `y` rỗng, khác kích thước, chứa `NaN`/`Inf`, hoặc $\lambda \notin [0, 1]$.
* **Ví dụ đầu vào – đầu ra:**
  * Đầu vào: `x = [0.0, 0.0]`, `y = [2.0, 4.0]`, `lam = 0.25`
  * Đầu ra: `array([1.5, 3.0])`
* **Tiêu chí nghiệm thu & Kiểm thử:** Khớp giá trị giải tích tại $\lambda = 0$ (trả về $y$), $\lambda = 1$ (trả về $x$), $\lambda = 0.5$ (trung điểm) và ném `ValueError` khi $\lambda = -0.1$ hoặc $\lambda = 1.1$.

---

#### 1.2. `convex_combination(points, weights)`
* **Mục đích:** Tính tổ hợp lồi của $k$ điểm trong $\mathbb{R}^n$.
* **Cơ sở lý thuyết & Công thức (A):**
  $$x = \sum_{i=1}^{k} t_i x^i$$
* **Giải thích ký hiệu & Điều kiện áp dụng (A):**
  * $x^1, x^2, \dots, x^k \in \mathbb{R}^n$: hệ $k$ điểm đã cho.
  * $t_1, t_2, \dots, t_k \in \mathbb{R}$: các trọng số không âm ($t_i \ge 0$) thỏa mãn $\sum_{i=1}^{k} t_i = 1$.
* **Tham số đầu vào (B):**
  * `points`: `np.ndarray` 2 chiều kích thước `(k, n)` ($k \ge 1, n \ge 1$).
  * `weights`: `np.ndarray` 1 chiều kích thước `(k,)`.
* **Kết quả trả về (B):** `np.ndarray` 1 chiều kích thước `(n,)` là điểm tổ hợp lồi thuộc đa diện lồi sinh bởi $k$ điểm.
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu số lượng điểm $k$ không khớp kích thước `weights`, có trọng số âm ($t_i < -\text{tol}$), hoặc $|\sum t_i - 1| > \text{tol}$ (với $\text{tol} = 10^{-9}$).
* **Ví dụ đầu vào – đầu ra:**
  * Đầu vào: `points = [[0, 0], [3, 0], [0, 3]]`, `weights = [1/3, 1/3, 1/3]`
  * Đầu ra: `array([1.0, 1.0])`
* **Tiêu chí nghiệm thu & Kiểm thử:** Kiểm tra trọng tâm tam giác, kiểm tra các đỉnh đơn vị và ném `ValueError` khi tổng trọng số $\neq 1$ hoặc có trọng số âm.

---

#### 1.3. `is_segment_in_set(x, y, in_set_func, num_points=100)`
* **Mục đích:** Kiểm tra thực nghiệm điều kiện đoạn thẳng nối $x, y$ có nằm trọn trong tập $D \subset \mathbb{R}^n$ hay không.
* **Cơ sở lý thuyết & Công thức (A):**
  $$\forall x, y \in D, \forall \lambda \in [0, 1] \implies \lambda x + (1 - \lambda)y \in D$$
* **Tham số đầu vào (B):**
  * `x`, `y`: `np.ndarray` 1 chiều kích thước `(n,)`.
  * `in_set_func`: `Callable[[np.ndarray], bool]` hàm xác định phần tử có thuộc $D$ hay không.
  * `num_points`: `int` ($\ge 2$, mặc định `100`), số điểm chia đều trên đoạn $[0, 1]$.
* **Kết quả trả về (B):** `bool` (`True` nếu tất cả điểm mẫu trên đoạn thẳng đều thuộc $D$, `False` nếu ngược lại).
* **Xử lý đầu vào không hợp lệ (B):** Ném `TypeError` nếu `in_set_func` không gọi được; `ValueError` nếu `num_points < 2` hoặc `x, y` sai kích thước.
* **Ví dụ đầu vào – đầu ra:**
  * Đầu vào: $D$ là hình cầu đơn vị $\|z\|_2 \le 1$, `x = [0.5, 0]`, `y = [0, 0.5]` $\implies$ `True`.
  * Đầu vào: $D$ là hình vành khăn $1 \le \|z\|_2 \le 2$, `x = [-1.5, 0]`, `y = [1.5, 0]` $\implies$ `False`.
* **Tiêu chí nghiệm thu & Kiểm thử:** Trả về `True` với tập lồi chuẩn (nửa không gian, hình cầu) và `False` với tập lõm/hình vành khăn.

---

#### 1.4. `in_hyperplane(x, a, b, tol=1e-9)` & `in_halfspace(x, a, b, sign="<=", tol=1e-9)` & `in_closed_ball(x, center, r, tol=1e-9)`
* **Mục đích:** Kiểm tra điểm $x \in \mathbb{R}^n$ có thuộc các tập lồi cơ bản hay không.
* **Cơ sở lý thuyết & Công thức (A):**
  * Siêu phẳng: $D_1 = \{x \in \mathbb{R}^n : a^T x = b\}$
  * Nửa không gian: $D_2 = \{x \in \mathbb{R}^n : a^T x \le (\ge) b\}$
  * Hình cầu đóng: $B(a, r) = \{x \in \mathbb{R}^n : \|x - a\|_2 \le r\}$ ($r > 0$)
* **Tham số đầu vào & Xử lý biên (B):**
  * `x`, `a` (hoặc `center`): `np.ndarray` 1 chiều kích thước `(n,)`.
  * `b`: `float`; `r`: `float` ($r > 0$); `sign`: `Literal["<=", ">="]`; `tol`: `float` (mặc định `1e-9` để tránh sai số dấu phẩy động tại biên).
* **Kết quả trả về (B):** `bool`.
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu $r \le 0$, `sign` khác `"<="` / `">="`, hoặc sai chiều véc-tơ.
* **Ví dụ đầu vào – đầu ra:**
  * `in_hyperplane([1, 2], [2, 1], 4)` $\implies$ `True` (vì $2\cdot 1 + 1\cdot 2 = 4$).
  * `in_closed_ball([3, 4], [0, 0], 5)` $\implies$ `True` (vì $\sqrt{3^2+4^2} = 5 \le 5$).
* **Tiêu chí nghiệm thu & Kiểm thử:** Kiểm tra điểm nằm trong, nằm chính xác trên biên (có tính đến sai số máy) và nằm ngoài các tập $D_1, D_2, B(a, r)$.

---

### Nhóm chức năng 2: Kiểm tra hàm lồi (`convexity.py`)

#### 2.1. `is_convex_function_zeroth_order(f, domain_points, num_samples=200, tol=1e-9)`
* **Mục đích:** Kiểm tra tính lồi của hàm số $f: X \to \mathbb{R}$ bằng định nghĩa (bất đẳng thức Jensen) trên tập điểm mẫu thuộc miền lồi $X$.
* **Cơ sở lý thuyết & Công thức (A):**
  $$f(tu + (1 - t)v) \le t f(u) + (1 - t)f(v), \quad \forall u, v \in X, \forall t \in [0, 1]$$
* **Tham số đầu vào (B):**
  * `f`: `Callable[[np.ndarray], float]` hàm mục tiêu nhận véc-tơ `(n,)` trả về số thực.
  * `domain_points`: `np.ndarray` 2 chiều kích thước `(m, n)` ($m \ge 2$), tập các điểm mẫu thuộc miền xác định lồi $X$.
  * `num_samples`: `int` ($\ge 1$), số cặp $(u, v)$ và hệ số $t \in [0, 1]$ được kiểm tra ngẫu nhiên (với `seed` cố định để tái lập kết quả).
  * `tol`: `float` (mặc định `1e-9`).
* **Kết quả trả về (B):** `bool` (`True` nếu thỏa $f(tu + (1-t)v) \le t f(u) + (1-t)f(v) + \text{tol}$ trên mọi mẫu kiểm tra).
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu `domain_points` có ít hơn 2 điểm hoặc giá trị hàm `f` trả về `NaN`/`Inf`.
* **Ví dụ đầu vào – đầu ra:**
  * Với $f(x) = x_1^2 + x_2^2$: trả về `True`.
  * Với $f(x) = -x_1^2$: trả về `False`.

---

#### 2.2. `is_convex_function_first_order(f, grad_f, domain_points, tol=1e-9)`
* **Mục đích:** Kiểm tra điều kiện lồi bậc 1 đối với hàm khả vi $f$ trên miền lồi $X$.
* **Cơ sở lý thuyết & Công thức (A):**
  $$f(u) \ge f(v) + \nabla f(v)^T (u - v), \quad \forall u, v \in \text{dom}(f) = X$$
* **Tham số đầu vào (B):**
  * `f`: `Callable[[np.ndarray], float]`.
  * `grad_f`: `Callable[[np.ndarray], np.ndarray]` trả về gradient $\nabla f(v) \in \mathbb{R}^n$.
  * `domain_points`: `np.ndarray` kích thước `(m, n)` ($m \ge 2$).
* **Kết quả trả về (B):** `bool` (`True` nếu mọi cặp $(u, v)$ trong `domain_points` thỏa $f(u) \ge f(v) + \nabla f(v)^T(u - v) - \text{tol}$).
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu kích thước `grad_f(v)` không khớp `(n,)` hoặc `domain_points` không hợp lệ.
* **Ví dụ đầu vào – đầu ra:**
  * Với $f(x) = e^{2x}$, $\nabla f(x) = 2e^{2x}$ trên $[-2, 2]$ $\implies$ `True`.
  * Với $f(x) = x^3$, $\nabla f(x) = 3x^2$ trên $[-2, 2]$ $\implies$ `False`.

---

#### 2.3. `is_convex_function_second_order(hess_f, domain_points, strict=False, tol=1e-9)`
* **Mục đích:** Kiểm tra tính lồi (hoặc lồi chặt) của hàm có đạo hàm cấp 2 thông qua tính bán xác định dương (hoặc xác định dương) của ma trận Hesse.
* **Cơ sở lý thuyết & Công thức (A):**
  $$\nabla^2 f(x) \succeq 0 \text{ (lồi)} \quad \text{hoặc} \quad \nabla^2 f(x) \succ 0 \text{ (lồi chặt)}, \quad \forall x \in \text{dom}(f)$$
* **Giải thích ký hiệu & Triển khai (A & B):**
  * $\nabla^2 f(x) \in \mathbb{R}^{n \times n}$ là ma trận Hesse tại $x$.
  * *(B)* Kiểm tra tính đối xứng $\|\nabla^2 f(x) - \nabla^2 f(x)^T\|_\infty \le \text{tol}$ và tính giá trị riêng nhỏ nhất $\lambda_{\min}$ bằng `np.linalg.eigvalsh`: nếu `strict=False` yêu cầu $\lambda_{\min} \ge -\text{tol}$; nếu `strict=True` yêu cầu $\lambda_{\min} > \text{tol}$.
* **Tham số đầu vào (B):**
  * `hess_f`: `Callable[[np.ndarray], np.ndarray]` trả về ma trận vuông `(n, n)`.
  * `domain_points`: `np.ndarray` kích thước `(m, n)` ($m \ge 1$).
  * `strict`: `bool` (mặc định `False`).
* **Kết quả trả về (B):** `bool`.
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu ma trận Hesse trả về không vuông `(n, n)` hoặc không đối xứng.
* **Ví dụ đầu vào – đầu ra:**
  * Hàm hyperbolic $z = x^2 - y^2$ có $\nabla^2 f = \begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$ ($\lambda_{\min} = -2 < 0$) $\implies$ `False`.
  * Hàm toàn phương $f(x) = x^T \begin{pmatrix} 4 & 1 \\ 1 & 2 \end{pmatrix} x$ ($\lambda_{\min} \approx 1.586 > 0$) $\implies$ `True` (cả `strict=True`).

---

### Nhóm chức năng 3: Quy hoạch tuyến tính (`linear_programming.py`)

#### 3.1. `solve_lp(c, G=None, h=None, A=None, b=None, d=0.0, bounds=None)`
* **Mục đích:** Giải bài toán quy hoạch tuyến tính (QHTT) dạng tổng quát hoặc dạng chuẩn.
* **Cơ sở lý thuyết & Công thức (A):**
  * **Dạng tổng quát:**
    $$x^* = \arg\min_{x \in \mathbb{R}^n} (c^T x + d) \quad \text{thỏa} \quad \begin{cases} Gx \le h \\ Ax = b \end{cases}$$
  * **Dạng chuẩn:** Khi $G = -I_n, h = 0$ (tức $x \ge 0$) và $Ax = b$.
* **Giải thích ký hiệu & Điều kiện áp dụng (A):**
  * $c, x \in \mathbb{R}^n$; $d \in \mathbb{R}$; $G \in \mathbb{R}^{m \times n}, h \in \mathbb{R}^m$; $A \in \mathbb{R}^{k \times n}, b \in \mathbb{R}^k$.
* **Tham số đầu vào & Thư viện (B):**
  * `c`: `np.ndarray` 1 chiều `(n,)`; `d`: `float` (mặc định `0.0`).
  * `G`, `h`: `Optional[np.ndarray]` kích thước `(m, n)` và `(m,)`.
  * `A`, `b`: `Optional[np.ndarray]` kích thước `(k, n)` và `(k,)`.
  * `bounds`: `Optional[Sequence[Tuple[Optional[float], Optional[float]]]]` (mặc định `(None, None)` cho biến tự do hoặc `(0, None)` cho dạng chuẩn $x \ge 0$).
  * Sử dụng `scipy.optimize.linprog(..., method="highs")` hoặc `cvxopt.solvers.lp` *(cần xác nhận ở Mục 3)*.
* **Kết quả trả về (B):** `dict` gồm:
  * `"x_opt"`: `Optional[np.ndarray]` nghiệm $x^*$.
  * `"f_opt"`: `Optional[float]` giá trị tối ưu $c^T x^* + d$.
  * `"status"`: `Literal["optimal", "infeasible", "unbounded", "error"]`.
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu số cột của `G` hoặc `A` khác `n`, hoặc số hàng của `G` khác độ dài `h`, hoặc `A` khác độ dài `b`.
* **Ví dụ đầu vào – đầu ra (Ví dụ Bài toán Nhà xuất bản trong PDF trang 3–4):**
  * $c = [50, 80, 100, 40]$, $d = 0$, ràng buộc $x_1 + x_3 = 800$, $x_2 + x_4 = 600$, $x_1 + x_2 \le 1000$, $x_3 + x_4 \le 800$, $x \ge 0$.
  * Đầu ra: `x_opt = [800., 0., 0., 600.]`, `f_opt = 64000.0`, `status = "optimal"`.

---

#### 3.2. `solve_transportation(supply, demand, costs)`
* **Mục đích:** Giải bài toán vận tải đóng ($S = R$) và bài toán vận tải mở ($S \neq R$).
* **Cơ sở lý thuyết & Công thức (A):**
  * **BTVT đóng ($S = \sum_{i=1}^m S_i = \sum_{j=1}^n R_j = R$):**
    $$\min \sum_{i=1}^{m} \sum_{j=1}^{n} c_{ij} x_{ij} \quad \text{s.t.} \quad \sum_{j=1}^{n} x_{ij} = S_i,\; \sum_{i=1}^{m} x_{ij} = R_j,\; x_{ij} \ge 0$$
  * **BTVT mở ($S < R$):** Bổ sung trạm phát giả thứ $m+1$ với $S_{m+1} = R - S$ và $c_{m+1, j} = 0, \forall j$.
  * **BTVT mở ($S > R$):** Bổ sung trạm thu giả thứ $n+1$ với $R_{n+1} = S - R$ và $c_{i, n+1} = 0, \forall i$.
* **Tham số đầu vào (B):**
  * `supply`: `np.ndarray` `(m,)` ($S_i \ge 0$); `demand`: `np.ndarray` `(n,)` ($R_j \ge 0$); `costs`: `np.ndarray` `(m, n)` ($c_{ij} \ge 0$).
* **Kết quả trả về (B):** `dict` chứa `"plan"` (`np.ndarray` kích thước `(m, n)` – phương án thực tế không tính trạm giả), `"total_cost"` (`float`), `"balance_type"` (`"balanced"`, `"excess_demand"`, `"excess_supply"`), `"status"`.
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu kích thước `costs` không khớp `(len(supply), len(demand))` hoặc có giá trị âm.

---

### Nhóm chức năng 4: Quy hoạch toàn phương (`quadratic_programming.py`)

#### 4.1. `solve_qp(P, q, G=None, h=None, A=None, b=None, c=0.0)`
* **Mục đích:** Giải bài toán quy hoạch toàn phương lồi có ràng buộc tuyến tính.
* **Cơ sở lý thuyết & Công thức (A):**
  $$x^* = \arg\min_{x \in \mathbb{R}^n} \left(\frac{1}{2} x^T P x + q^T x + c\right) \quad \text{thỏa} \quad \begin{cases} Gx \le h \\ Ax = b \end{cases}$$
* **Giải thích ký hiệu & Điều kiện áp dụng (A):**
  * $P \in \mathbb{R}^{n \times n}$: ma trận vuông cấp $n$, đối xứng, bán xác định dương ($P \succeq 0$).
  * $q \in \mathbb{R}^n$, $c \in \mathbb{R}$, $G \in \mathbb{R}^{m \times n}, h \in \mathbb{R}^m$, $A \in \mathbb{R}^{k \times n}, b \in \mathbb{R}^k$.
* **Tham số đầu vào & Thư viện (B):**
  * Gọi bộ giải `cvxopt.solvers.qp(P, q, G, h, A, b)` theo gợi ý Mục 5.3.4c của giáo trình.
  * Kiểm tra trước điều kiện $P = P^T$ và $\lambda_{\min}(P) \ge -10^{-9}$.
* **Kết quả trả về (B):** `dict` gồm `"x_opt"`, `"f_opt"` (đã cộng thêm hằng số $c$), `"status"`.
* **Xử lý đầu vào không hợp lệ (B):** Ném `ValueError` nếu `P` không vuông, không đối xứng, không bán xác định dương, hoặc kích thước `q, G, h, A, b` không tương thích.

---

#### 4.2. `shortest_distance_to_polyhedron(point_a, G, h)`
* **Mục đích:** Tìm điểm $x^*$ trên đa diện lồi $D = \{x \in \mathbb{R}^n : Gx \le h\}$ gần điểm $a \in \mathbb{R}^n$ nhất và tính khoảng cách Euclidean ngắn nhất $\|x^* - a\|_2$.
* **Cơ sở lý thuyết & Công thức (A & C):**
  * Bài toán gốc (PDF trang 12): Cực tiểu hóa bình phương khoảng cách $\|x - a\|_2^2 = x^T I x - 2a^T x + a^T a$ trên $Gx \le h$.
  * **Lưu ý hiệu đính công thức (C):** PDF trang 12 viết biểu thức QP là $\frac{1}{2}x^T I x - \frac{1}{2}a^T x + \frac{1}{2}a^T a$ (thiếu hệ số 2 ở số hạng chéo so với $\frac{1}{2}\|x-a\|_2^2$). Trong code cài đặt công thức toán học chuẩn:
    $$x^* = \arg\min_{Gx \le h} \left(\frac{1}{2} x^T I x - a^T x + \frac{1}{2} a^T a\right) = \arg\min_{Gx \le h} \frac{1}{2}\|x - a\|_2^2$$
    tức truyền $P = I_n$, $q = -a$, $c = \frac{1}{2}a^T a$ vào `solve_qp`.
* **Tham số đầu vào (B):** `point_a` (`np.ndarray` `(n,)`), `G` (`np.ndarray` `(m, n)`), `h` (`np.ndarray` `(m,)`).
* **Kết quả trả về (B):** `dict` gồm `"closest_point"` ($x^*$), `"min_distance"` ($\|x^* - a\|_2$), `"status"`.
* **Ví dụ đầu vào – đầu ra:**
  * Đa diện $D = \{x \in \mathbb{R}^2 : x_1 \ge 0, x_2 \ge 0, x_1 + x_2 \le 1\}$, điểm ngoài $a = [1.0, 1.0]$.
  * Đầu ra: `closest_point = [0.5, 0.5]`, `min_distance = 0.70710678` ($\frac{\sqrt{2}}{2}$).

---

### Nhóm chức năng 5: Thuật toán tối ưu lặp (`iterative_optimizers.py`)

*(Ghi chú: PDF Mục 5.3.4b chỉ nêu tên phương pháp Gradient descent và Newton mà không ghi công thức lặp; phần dưới đây là công thức chuẩn được nhóm bổ sung theo mục (B)).*

#### 5.1. `gradient_descent(f, grad_f, x0, lr=0.01, tol=1e-6, max_iter=1000)`
* **Mục đích:** Tìm cực tiểu không ràng buộc của hàm khả vi $f: \mathbb{R}^n \to \mathbb{R}$ bằng phương pháp hạ gradient.
* **Công thức cập nhật & Điều kiện dừng (B):**
  $$x^{(k+1)} = x^{(k)} - \eta \nabla f(x^{(k)}), \quad k = 0, 1, 2, \dots$$
  * Điều kiện dừng: $\|\nabla f(x^{(k)})\|_2 \le \text{tol}$ hoặc đạt số vòng lặp tối đa `max_iter`.
* **Tham số đầu vào (B):**
  * `f`: `Callable[[np.ndarray], float]`.
  * `grad_f`: `Callable[[np.ndarray], np.ndarray]`.
  * `x0`: `np.ndarray` `(n,)` điểm khởi tạo.
  * `lr` ($\eta$): `float` ($> 0$, mặc định `0.01`).
  * `tol`: `float` ($> 0$, mặc định `1e-6`).
  * `max_iter`: `int` ($\ge 1$, mặc định `1000`).
* **Kết quả trả về (B):** `dict` gồm `"x_opt"`, `"f_opt"`, `"iterations"`, `"converged"` (`bool`), `"history"` (`list[float]` giá trị $f(x^{(k)})$), `"status"`.
* **Xử lý đầu vào không hợp lệ & Biên (B):**
  * Ném `ValueError` nếu `lr <= 0`, `tol <= 0`, `max_iter < 1`, hoặc `x0` không hợp lệ.
  * Nếu trong quá trình lặp xuất hiện `NaN`/`Inf` (do `lr` quá lớn gây phân kỳ), dừng sớm và trả về `"status": "diverged"`, `"converged": False`.
* **Ví dụ đầu vào – đầu ra:**
  * Hàm $f(x) = (x_1 - 3)^2 + 2(x_2 + 1)^2$, $\nabla f(x) = [2(x_1 - 3), 4(x_2 + 1)]$, `x0 = [0.0, 0.0]`, `lr = 0.1`, `tol = 1e-8`.
  * Đầu ra: `x_opt ≈ [3.0, -1.0]`, `f_opt ≈ 0.0`, `converged = True`.

---

#### 5.2. `newton_method(f, grad_f, hess_f, x0, tol=1e-6, max_iter=100)`
* **Mục đích:** Tìm cực tiểu không ràng buộc của hàm khả vi hai lần $f: \mathbb{R}^n \to \mathbb{R}$ bằng phương pháp Newton.
* **Công thức cập nhật & Điều kiện dừng (B):**
  $$x^{(k+1)} = x^{(k)} - \left[\nabla^2 f(x^{(k)})\right]^{-1} \nabla f(x^{(k)})$$
  *(Triển khai thực tế giải hệ tuyến tính $\nabla^2 f(x^{(k)}) \Delta x = -\nabla f(x^{(k)})$ bằng `np.linalg.solve` để ổn định số học).*
  * Điều kiện dừng: $\|\nabla f(x^{(k)})\|_2 \le \text{tol}$ hoặc $\|\Delta x\|_2 \le \text{tol}$.
* **Tham số đầu vào (B):**
  * `f`, `grad_f`, `hess_f`: các hàm tính giá trị, gradient và ma trận Hesse.
  * `x0`: `np.ndarray` `(n,)`.
  * `tol`: `float` ($> 0$, mặc định `1e-6`); `max_iter`: `int` ($\ge 1$, mặc định `100`).
* **Kết quả trả về (B):** `dict` gồm `"x_opt"`, `"f_opt"`, `"iterations"`, `"converged"` (`bool`), `"history"`, `"status"`.
* **Xử lý đầu vào không hợp lệ & Biên (B):**
  * Nếu ma trận Hesse $\nabla^2 f(x^{(k)})$ suy biến (`np.linalg.LinAlgError`), ném `ValueError` hoặc trả về `"status": "singular_hessian"` với thông báo rõ ràng.
* **Ví dụ đầu vào – đầu ra:**
  * Với hàm toàn phương lồi chặt $f(x) = \frac{1}{2}x^T P x + q^T x + c$ ($P \succ 0$), từ bất kỳ $x^{(0)} \in \mathbb{R}^n$ nào, thuật toán hội tụ chính xác về $x^* = -P^{-1}q$ chỉ sau **1 bước lặp**.

---

## 3. CÁC NỘI DUNG CÒN CẦN NHÓM XÁC NHẬN (Mục C)

1. **Thư viện giải LP và QP:** Mục 5.3.4c của PDF nhắc tới `CVXOPT` cho tối ưu lồi. Nhóm cần chốt dùng `cvxopt` cho cả `solve_lp` và `solve_qp`, hay dùng `scipy.optimize.linprog` cho `solve_lp` và `cvxopt.solvers.qp` cho `solve_qp` (để đồng bộ với `requirements.txt` chung của repository).
2. **Xác nhận hiệu đính ví dụ khoảng cách tới đa diện lồi (Mục 4.2):** Xác nhận sử dụng công thức toán học đúng $\frac{1}{2}x^T I x - a^T x + \frac{1}{2}a^T a$ thay cho biểu thức in thiếu hệ số $2$ trong slide trang 12 của giáo trình.
3. **Mở rộng dòng tìm kiếm (Backtracking Line Search) cho GD/Newton:** Xác nhận `gradient_descent` và `newton_method` chỉ cần bước nhảy cố định (với GD) và bước chuẩn $\alpha = 1$ (với Newton) như đặc tả trên, hay cần bổ sung điều kiện Armijo backtracking line search.