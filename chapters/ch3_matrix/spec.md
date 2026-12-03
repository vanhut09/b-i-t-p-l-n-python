# Spec – Chương 3: Giải tích Ma trận (Matrix Calculus)

Nguồn: *Phương pháp toán trong Machine Learning*, Chương 3 (mục 3.1 – 3.7).

## 1. Mục tiêu
Cài đặt bằng Python (NumPy) các công thức giải tích ma trận trong chương 3 và
cung cấp công cụ kiểm tra đạo hàm bằng Numerical Gradient.

## 2. Quy ước
- Véc tơ luôn là véc tơ cột, kiểu `np.ndarray`.
- Đạo hàm của f: R^n -> R là véc tơ ∇f(x) ∈ R^n (3.6); Hessian ∇²f(x) ∈ R^{n×n} (3.7).
- Đạo hàm của f: R^{m×n} -> R là ma trận cùng kích thước với X (3.8).
- Đạo hàm của f: R^n -> R^m là ma trận **n×m**, cột j là ∇f_j(x) (3.9),
  tức là chuyển vị của Jacobian thông thường.
- Sai số cho phép khi so sánh số: `1e-5` (mặc định).

## 3. Hàm cần cài đặt (file `chap3.py`)

### 3.1 Xấp xỉ hàm một biến
| Hàm | Mô tả |
|---|---|
| `nth_derivative_sin(x, n)` | sin^(n)(x) = sin(x + nπ/2) |
| `nth_derivative_cos(x, n)` | cos^(n)(x) = cos(x + nπ/2) |
| `nth_derivative_power(x, k, n)` | (x^k)^(n) = k(k-1)...(k-n+1) x^(k-n), =0 nếu n>k |
| `taylor_approx(derivs, t, x, n)` | Công thức (3.3), `derivs[i]` = f^(i)(t) |
| `taylor_exp(x, n)` | Mac Laurin của e^x (Ví dụ 2) |
| `taylor_sin(x, n)` | Mac Laurin của sin x |

### 3.2 Hàm nhiều biến, cực trị
| Hàm | Mô tả |
|---|---|
| `classify_stationary_point(H)` | Dùng Hessian: `"min"`, `"max"`, `"saddle"`, `"unknown"` |
| `classify_stationary_point_2d(A, B, C)` | Hệ quả 2 biến: Δ = AC − B² |

### 3.3 – 3.4 Đạo hàm số (kiểm tra)
| Hàm | Mô tả |
|---|---|
| `numerical_gradient(f, x, eps)` | Sai phân trung tâm (3.18): [f(x+ε)−f(x−ε)]/2ε, cho x là véc tơ hoặc ma trận |
| `numerical_hessian(f, x, eps)` | Hessian bằng sai phân |
| `numerical_jacobian_T(f, x, eps)` | Đạo hàm của f: R^n→R^m, trả về ma trận n×m |
| `check_gradient(f, grad_f, x, tol)` | So sánh đạo hàm giải tích với đạo hàm số |

### 3.5 Quy tắc tích và quy tắc chuỗi
| Hàm | Mô tả |
|---|---|
| `product_rule(Jf, Jg, fx, gx)` | ∇(fᵀg) = ∇f·g + ∇g·f (3.11) |
| `chain_rule(Jf, Jg_at_fx)` | ∇(g∘f)(x) = ∇f(x)·∇g(f(x)) (3.13) |

### 3.6 Đạo hàm các hàm thường gặp (bảng cuối mục 3.6)
| Hàm f | Đạo hàm | Hàm cài đặt |
|---|---|---|
| aᵀx | a | `grad_linear(a)` |
| Ax | Aᵀ | `grad_Ax(A)` |
| xᵀAx | (A+Aᵀ)x | `grad_quadratic(A, x)` |
| ‖Ax−b‖² | 2Aᵀ(Ax−b) | `grad_norm_sq_Axb(A, x, b)` |
| xᵀa · xᵀb | (abᵀ+baᵀ)x | `grad_xa_xb(a, b, x)` |
| trace(AX) | Aᵀ | `grad_trace_AX(A)` |
| aᵀXb | abᵀ | `grad_aXb(a, b)` |
| ‖X‖²_F | 2X | `grad_frobenius_sq(X)` |
| trace(XᵀAX) | (A+Aᵀ)X | `grad_trace_XtAX(A, X)` |
| ‖AX−B‖²_F | 2Aᵀ(AX−B) | `grad_frobenius_AXB(A, X, B)` |
| det(X) | det(X)·X⁻ᵀ (0 nếu X suy biến, theo bảng sách) | `grad_det(X)` |

## 4. Yêu cầu đầu vào / lỗi
- `grad_det` yêu cầu X vuông, nếu không `raise ValueError`.
- Các hàm kiểm tra kích thước: sai kích thước -> `raise ValueError`.
- `taylor_approx`: `n >= 0`.

## 5. Ví dụ kiểm thử bắt buộc (lấy từ giáo trình)
- VD7: f = x1² − 2x1x2 + 2x2² → ∇f = [2x1−2x2, 4x2−2x1], ∇²f = [[2,-2],[-2,4]]
- VD8: f(X) = ‖X‖²_F → ∇f = 2X
- VD9: f(x,y) = (x+y, x·y, x−y) → ∇f = [[1,y,1],[1,x,-1]]
- VD10: f=(x,x+y,y), g=(x,x−y,y) → ∇(fᵀg) = (4x, 0)
- VD11: f(x,y,z)=(y,z,x), g(x,y,z)=(x+z, y−z) → ∇(g∘f) = [[1,-1],[1,0],[0,1]]
- Ví dụ 5/6 (mục 3.2.4): cực tiểu của x²+y²+z²−2z tại (0,0,1) bằng −1 (sách ghi −2 là nhầm); z=x²−y² có điểm yên ngựa.

## 6. Tiêu chí hoàn thành
- `python testcase.py` chạy xong, in `ALL TESTS PASSED`.
