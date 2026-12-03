"""Chương 3 – Giải tích Ma trận (Matrix Calculus).

Quy ước (theo giáo trình):
  * f: R^n -> R      : grad là véc tơ n×1, Hessian n×n
  * f: R^{m×n} -> R  : grad là ma trận m×n
  * f: R^n -> R^m    : "đạo hàm" là ma trận n×m (cột j = grad f_j), tức Jacobian chuyển vị
"""
import math
import numpy as np


# ----------------------------------------------------------------------------
# 3.1 Xấp xỉ hàm một biến
# ----------------------------------------------------------------------------
def nth_derivative_sin(x, n):
    """sin^(n)(x) = sin(x + n*pi/2)."""
    return np.sin(x + n * np.pi / 2)


def nth_derivative_cos(x, n):
    """cos^(n)(x) = cos(x + n*pi/2)."""
    return np.cos(x + n * np.pi / 2)


def nth_derivative_power(x, k, n):
    """(x^k)^(n) = k(k-1)...(k-n+1) x^(k-n) nếu n <= k, ngược lại 0 (k nguyên >= 0)."""
    if n > k:
        return 0.0
    coef = 1.0
    for i in range(n):
        coef *= (k - i)
    return coef * x ** (k - n)


def taylor_approx(derivs, t, x, n):
    """Công thức (3.3): f(x) ≈ sum_{i=0..n} f^(i)(t)/i! * (x-t)^i.

    derivs[i] = f^(i)(t), cần len(derivs) >= n+1.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    if len(derivs) < n + 1:
        raise ValueError("need at least n+1 derivatives")
    return sum(derivs[i] / math.factorial(i) * (x - t) ** i for i in range(n + 1))


def taylor_exp(x, n):
    """Mac Laurin của e^x đến cấp n (Ví dụ 2)."""
    return sum(x ** i / math.factorial(i) for i in range(n + 1))


def taylor_sin(x, n):
    """Mac Laurin của sin x đến cấp n (dùng sin^(i)(0) = sin(i*pi/2))."""
    derivs = [round(math.sin(i * math.pi / 2)) for i in range(n + 1)]
    return taylor_approx(derivs, 0.0, x, n)


# ----------------------------------------------------------------------------
# 3.2.4 Cực trị hàm nhiều biến
# ----------------------------------------------------------------------------
def classify_stationary_point(H, tol=1e-10):
    """Phân loại điểm dừng qua trị riêng của Hessian đối xứng H.

    Trả về "min", "max", "saddle" hoặc "unknown" (bán xác định -> chưa kết luận).
    """
    H = np.asarray(H, dtype=float)
    if H.ndim != 2 or H.shape[0] != H.shape[1]:
        raise ValueError("Hessian must be square")
    w = np.linalg.eigvalsh((H + H.T) / 2)
    if np.all(w > tol):
        return "min"
    if np.all(w < -tol):
        return "max"
    if np.any(w > tol) and np.any(w < -tol):
        return "saddle"
    return "unknown"


def classify_stationary_point_2d(A, B, C, tol=1e-12):
    """Hệ quả cho hàm 2 biến: Δ = A*C - B^2."""
    delta = A * C - B ** 2
    if delta < -tol:
        return "saddle"
    if delta > tol:
        return "min" if A > 0 else "max"
    return "unknown"


# ----------------------------------------------------------------------------
# 3.7 Kiểm tra đạo hàm (Numerical Gradient)
# ----------------------------------------------------------------------------
def numerical_gradient(f, x, eps=1e-6):
    """Sai phân trung tâm (3.18) cho f: R^n (hoặc R^{m×n}) -> R.

    Trả về mảng cùng shape với x.
    """
    x = np.array(x, dtype=float)
    g = np.zeros_like(x)
    it = np.nditer(x, flags=["multi_index"])
    while not it.finished:
        idx = it.multi_index
        old = x[idx]
        x[idx] = old + eps
        fp = f(x)
        x[idx] = old - eps
        fm = f(x)
        x[idx] = old
        g[idx] = (fp - fm) / (2 * eps)
        it.iternext()
    return g


def numerical_hessian(f, x, eps=1e-4):
    """Hessian số của f: R^n -> R (ma trận n×n)."""
    x = np.array(x, dtype=float).ravel()
    n = x.size
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            xpp = x.copy(); xpp[i] += eps; xpp[j] += eps
            xpm = x.copy(); xpm[i] += eps; xpm[j] -= eps
            xmp = x.copy(); xmp[i] -= eps; xmp[j] += eps
            xmm = x.copy(); xmm[i] -= eps; xmm[j] -= eps
            H[i, j] = (f(xpp) - f(xpm) - f(xmp) + f(xmm)) / (4 * eps ** 2)
    return H


def numerical_jacobian_T(f, x, eps=1e-6):
    """Đạo hàm số của f: R^n -> R^m, trả về ma trận n×m (quy ước (3.9))."""
    x = np.array(x, dtype=float).ravel()
    m = np.asarray(f(x)).ravel().size
    J = np.zeros((x.size, m))
    for i in range(x.size):
        xp = x.copy(); xp[i] += eps
        xm = x.copy(); xm[i] -= eps
        J[i, :] = (np.asarray(f(xp)).ravel() - np.asarray(f(xm)).ravel()) / (2 * eps)
    return J


def check_gradient(f, grad_f, x, tol=1e-5, eps=1e-6):
    """True nếu đạo hàm giải tích grad_f(x) khớp đạo hàm số trong sai số tol."""
    analytic = np.asarray(grad_f(x), dtype=float)
    numeric = numerical_gradient(f, x, eps)
    return bool(np.allclose(analytic, numeric, atol=tol, rtol=tol))


# ----------------------------------------------------------------------------
# 3.5 Quy tắc tích và quy tắc chuỗi
# ----------------------------------------------------------------------------
def product_rule(Jf, Jg, fx, gx):
    """(3.11): ∇(f^T g) = ∇f · g + ∇g · f.

    Jf, Jg: ma trận n×m (đạo hàm của f, g); fx, gx: véc tơ giá trị f(x), g(x).
    """
    Jf, Jg = np.asarray(Jf, float), np.asarray(Jg, float)
    fx, gx = np.asarray(fx, float).ravel(), np.asarray(gx, float).ravel()
    if Jf.shape != Jg.shape or Jf.shape[1] != fx.size or fx.size != gx.size:
        raise ValueError("shape mismatch")
    return Jf @ gx + Jg @ fx


def chain_rule(Jf, Jg_at_fx):
    """(3.13): ∇(g∘f)(x) = ∇f(x) · ∇g(f(x)).

    Jf: n×m, Jg_at_fx: m×p  ->  n×p.
    """
    Jf, Jg_at_fx = np.asarray(Jf, float), np.asarray(Jg_at_fx, float)
    if Jf.shape[1] != Jg_at_fx.shape[0]:
        raise ValueError("shape mismatch")
    return Jf @ Jg_at_fx


# ----------------------------------------------------------------------------
# 3.6 Đạo hàm các hàm thường gặp
# ----------------------------------------------------------------------------
def grad_linear(a):
    """f(x) = a^T x  ->  ∇f = a."""
    return np.asarray(a, float).copy()


def grad_Ax(A):
    """f(x) = A x  ->  đạo hàm = A^T (n×m)."""
    return np.asarray(A, float).T.copy()


def grad_quadratic(A, x):
    """f(x) = x^T A x  ->  ∇f = (A + A^T) x."""
    A, x = np.asarray(A, float), np.asarray(x, float)
    if A.shape[0] != A.shape[1] or A.shape[1] != x.shape[0]:
        raise ValueError("shape mismatch")
    return (A + A.T) @ x


def grad_norm_sq_Axb(A, x, b):
    """f(x) = ||Ax - b||_2^2  ->  ∇f = 2 A^T (Ax - b)."""
    A, x, b = np.asarray(A, float), np.asarray(x, float), np.asarray(b, float)
    if A.shape[1] != x.shape[0] or A.shape[0] != b.shape[0]:
        raise ValueError("shape mismatch")
    return 2 * A.T @ (A @ x - b)


def grad_xa_xb(a, b, x):
    """f(x) = (x^T a)(x^T b)  ->  ∇f = (a b^T + b a^T) x."""
    a, b, x = (np.asarray(v, float) for v in (a, b, x))
    return (np.outer(a, b) + np.outer(b, a)) @ x


def grad_trace_AX(A):
    """f(X) = trace(A X)  ->  ∇_X f = A^T."""
    return np.asarray(A, float).T.copy()


def grad_aXb(a, b):
    """f(X) = a^T X b  ->  ∇_X f = a b^T."""
    return np.outer(np.asarray(a, float), np.asarray(b, float))


def grad_frobenius_sq(X):
    """f(X) = ||X||_F^2  ->  ∇_X f = 2X."""
    return 2 * np.asarray(X, float)


def grad_trace_XtAX(A, X):
    """f(X) = trace(X^T A X)  ->  ∇_X f = (A + A^T) X."""
    A, X = np.asarray(A, float), np.asarray(X, float)
    if A.shape[0] != A.shape[1] or A.shape[1] != X.shape[0]:
        raise ValueError("shape mismatch")
    return (A + A.T) @ X


def grad_frobenius_AXB(A, X, B):
    """f(X) = ||AX - B||_F^2  ->  ∇_X f = 2 A^T (AX - B)."""
    A, X, B = (np.asarray(v, float) for v in (A, X, B))
    if A.shape[1] != X.shape[0] or (A @ X).shape != B.shape:
        raise ValueError("shape mismatch")
    return 2 * A.T @ (A @ X - B)


def grad_det(X, tol=1e-12):
    """f(X) = det(X)  ->  ∇_X f = det(X) * X^{-T}; bằng 0 nếu det X = 0 (theo bảng sách)."""
    X = np.asarray(X, float)
    if X.ndim != 2 or X.shape[0] != X.shape[1]:
        raise ValueError("X must be square")
    d = np.linalg.det(X)
    if abs(d) < tol:
        return np.zeros_like(X)
    return d * np.linalg.inv(X).T


if __name__ == "__main__":
    A = np.array([[1., 2.], [3., 4.]])
    x = np.array([1., 2.])
    print("grad x^T A x       =", grad_quadratic(A, x))
    print("numerical gradient =", numerical_gradient(lambda v: v @ A @ v, x))
