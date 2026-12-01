"""
Chapter 3 - Giai tich Ma tran (Matrix Calculus)
Quy uoc (theo giao trinh): dao ham cua f: R^n -> R^m la ma tran n x m,
tuc la grad f(x)[i, j] = d f_j / d x_i.
Chi dung numpy.
"""
import math
import numpy as np


# ---------------------------------------------------------------------------
# 3.1 Dao ham cap cao & xap xi Taylor
# ---------------------------------------------------------------------------
def nth_derivative_sin(x, n):
    """(sin x)^(n) = sin(x + n*pi/2)"""
    return math.sin(x + n * math.pi / 2)


def nth_derivative_cos(x, n):
    """(cos x)^(n) = cos(x + n*pi/2)"""
    return math.cos(x + n * math.pi / 2)


def nth_derivative_power(x, k, n):
    """(x^k)^(n) = k(k-1)...(k-n+1) x^(k-n) neu n <= k, nguoc lai 0 (k nguyen >= 0)."""
    if n > k:
        return 0.0
    coef = 1.0
    for i in range(n):
        coef *= (k - i)
    return coef * x ** (k - n)


def nth_derivative_exp(x, a, n):
    """(a^x)^(n) = (ln a)^n * a^x"""
    return math.log(a) ** n * a ** x


def nth_derivative_reciprocal(x, a, n):
    """(1/(x+a))^(n) = (-1)^n n! / (x+a)^(n+1)"""
    return (-1) ** n * math.factorial(n) / (x + a) ** (n + 1)


def nth_derivative_ln(x, a, n):
    """(ln(x+a))^(n) = (-1)^(n-1) (n-1)! / (x+a)^n, n >= 1"""
    if n < 1:
        raise ValueError("n phai >= 1")
    return (-1) ** (n - 1) * math.factorial(n - 1) / (x + a) ** n


def taylor_polynomial(deriv, t, x, n):
    """
    Xap xi f(x) ~ sum_{k=0}^{n} f^(k)(t) / k! * (x-t)^k   (3.3)
    deriv(k, t): ham tra ve dao ham cap k cua f tai t (k = 0 la chinh f).
    """
    return sum(deriv(k, t) / math.factorial(k) * (x - t) ** k for k in range(n + 1))


def maclaurin_exp(x, n):
    """e^x ~ 1 + x + x^2/2! + ... + x^n/n!   (vi du 2)"""
    return sum(x ** k / math.factorial(k) for k in range(n + 1))


def approx_e(n):
    """e ~ 1 + 1 + 1/2! + ... + 1/n!"""
    return maclaurin_exp(1.0, n)


# ---------------------------------------------------------------------------
# 3.7 Numerical gradient
# ---------------------------------------------------------------------------
def numerical_derivative_1d(f, x, eps=1e-5, mode="central"):
    """Xap xi f'(x): 'right' (3.16), 'left' (3.17), 'central' (3.18, sai so o(eps^2))."""
    if mode == "right":
        return (f(x + eps) - f(x)) / eps
    if mode == "left":
        return (f(x) - f(x - eps)) / eps
    if mode == "central":
        return (f(x + eps) - f(x - eps)) / (2 * eps)
    raise ValueError("mode phai la 'right', 'left' hoac 'central'")


def numerical_gradient(f, x, eps=1e-5):
    """
    Gradient so cho f: R^n (hoac R^{m x n}) -> R, ap dung (3.18) cho tung bien.
    Tra ve mang cung shape voi x.
    """
    x = np.array(x, dtype=float)
    grad = np.zeros_like(x)
    it = np.nditer(x, flags=["multi_index"])
    while not it.finished:
        idx = it.multi_index
        old = x[idx]
        x[idx] = old + eps
        f_plus = f(x)
        x[idx] = old - eps
        f_minus = f(x)
        x[idx] = old
        grad[idx] = (f_plus - f_minus) / (2 * eps)
        it.iternext()
    return grad


def numerical_jacobian(f, x, eps=1e-5):
    """Cho f: R^n -> R^m, tra ve ma tran n x m: J[i, j] = d f_j / d x_i  (3.9)."""
    x = np.array(x, dtype=float)
    n = x.size
    m = np.asarray(f(x)).size
    J = np.zeros((n, m))
    for i in range(n):
        e = np.zeros(n)
        e[i] = eps
        J[i, :] = (np.asarray(f(x + e)).ravel() - np.asarray(f(x - e)).ravel()) / (2 * eps)
    return J


def numerical_hessian(f, x, eps=1e-4):
    """Hessian so (n x n) cua f: R^n -> R bang sai phan huu han cap 2."""
    x = np.array(x, dtype=float)
    n = x.size
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            ei = np.zeros(n); ei[i] = eps
            ej = np.zeros(n); ej[j] = eps
            H[i, j] = (f(x + ei + ej) - f(x + ei - ej)
                       - f(x - ei + ej) + f(x - ei - ej)) / (4 * eps ** 2)
    return H


def check_gradient(f, grad_f, x, eps=1e-5, tol=1e-5):
    """Kiem tra dao ham giai tich grad_f bang numerical gradient (3.7)."""
    analytic = np.asarray(grad_f(x), dtype=float)
    numeric = numerical_gradient(f, x, eps)
    return bool(np.allclose(analytic, numeric, atol=tol, rtol=tol))


# ---------------------------------------------------------------------------
# 3.2 Cuc tri ham nhieu bien
# ---------------------------------------------------------------------------
def classify_critical_point(H, tol=1e-9):
    """
    Phan loai diem dung theo ma tran Hessian H (doi xung):
      'min'          : H xac dinh duong
      'max'          : H xac dinh am (u dat cuc dai)
      'saddle'       : H co ca tri rieng duong va am -> khong cuc tri
      'inconclusive' : H ban xac dinh (co tri rieng 0) -> chua ket luan
    """
    H = np.asarray(H, dtype=float)
    w = np.linalg.eigvalsh((H + H.T) / 2)
    if np.all(w > tol):
        return "min"
    if np.all(w < -tol):
        return "max"
    if np.any(w > tol) and np.any(w < -tol):
        return "saddle"
    return "inconclusive"


def classify_critical_point_2var(A, B, C):
    """
    He qua cuc tri ham 2 bien: A = f_xx, B = f_xy, C = f_yy, Delta = A*C - B^2.
      Delta < 0 -> 'saddle' (khong cuc tri)
      Delta > 0 -> 'min' neu A > 0, 'max' neu A < 0
      Delta = 0 -> 'inconclusive'
    """
    delta = A * C - B ** 2
    if delta < 0:
        return "saddle"
    if delta > 0:
        return "min" if A > 0 else "max"
    return "inconclusive"


# ---------------------------------------------------------------------------
# 3.3 - 3.4 Gradient, Hessian, Jacobian
# ---------------------------------------------------------------------------
def gradient_example7(x):
    """f(x1,x2) = x1^2 - 2 x1 x2 + 2 x2^2  ->  grad = [2x1-2x2, 4x2-2x1]"""
    x1, x2 = x
    return np.array([2 * x1 - 2 * x2, 4 * x2 - 2 * x1])


def hessian_example7(x=None):
    """Hessian cua vi du 7 (hang so)."""
    return np.array([[2.0, -2.0], [-2.0, 4.0]])


def jacobian_example9(x):
    """f(x,y) = (x+y, x*y, x-y)  ->  ma tran 2 x 3 = [[1,y,1],[1,x,-1]]"""
    x_, y_ = x
    return np.array([[1.0, y_, 1.0], [1.0, x_, -1.0]])


# ---------------------------------------------------------------------------
# 3.5 Quy tac tich & quy tac chuoi
# ---------------------------------------------------------------------------
def product_rule_grad(grad_f, grad_g, f_val, g_val):
    """
    grad (f^T g) = grad f . g + grad g . f     (3.11)
    grad_f, grad_g: n x m;  f_val, g_val: vector m. Tra ve vector n.
    """
    return np.asarray(grad_f) @ np.asarray(g_val) + np.asarray(grad_g) @ np.asarray(f_val)


def chain_rule_grad(grad_f, grad_g_at_f):
    """
    u(x) = g(f(x)):  grad u(x) = grad f(x) . grad g(f(x))     (3.13)
    grad_f: n x m,  grad_g_at_f: m x p  ->  n x p.  (khong doi thu tu nhan)
    """
    return np.asarray(grad_f) @ np.asarray(grad_g_at_f)


# ---------------------------------------------------------------------------
# 3.6 Dao ham cua mot so ham thuong gap  (tra ve gradient theo quy uoc n x m)
# ---------------------------------------------------------------------------
# --- bien vector ---
def f_norm_sq(x):
    return float(np.dot(x, x))


def grad_norm_sq(x):
    """f(x) = ||x||^2  ->  2x"""
    return 2 * np.asarray(x, dtype=float)


def f_linear(a, x):
    return float(np.dot(x, a))


def grad_linear(a, x=None):
    """f(x) = x^T a = a^T x  ->  a"""
    return np.asarray(a, dtype=float)


def grad_Ax(A):
    """f(x) = A x  ->  A^T  (n x m)"""
    return np.asarray(A, dtype=float).T


def f_quadratic(A, x):
    x = np.asarray(x, dtype=float)
    return float(x @ A @ x)


def grad_quadratic(A, x):
    """f(x) = x^T A x  ->  (A + A^T) x"""
    A = np.asarray(A, dtype=float)
    return (A + A.T) @ np.asarray(x, dtype=float)


def f_affine_norm_sq(A, b, x):
    r = np.asarray(A) @ np.asarray(x) - np.asarray(b)
    return float(r @ r)


def grad_affine_norm_sq(A, b, x):
    """f(x) = ||Ax - b||^2  ->  2 A^T (A x - b)"""
    A = np.asarray(A, dtype=float)
    return 2 * A.T @ (A @ np.asarray(x, dtype=float) - np.asarray(b, dtype=float))


def f_product_linear(a, b, x):
    return float(np.dot(x, a) * np.dot(x, b))


def grad_product_linear(a, b, x):
    """f(x) = (x^T a)(x^T b)  ->  (a b^T + b a^T) x"""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    return (np.outer(a, b) + np.outer(b, a)) @ np.asarray(x, dtype=float)


# --- bien ma tran ---
def f_frobenius_sq(X):
    return float(np.sum(np.asarray(X) ** 2))


def grad_frobenius_sq(X):
    """f(X) = ||X||_F^2  ->  2X"""
    return 2 * np.asarray(X, dtype=float)


def f_trace_AX(A, X):
    return float(np.trace(np.asarray(A) @ np.asarray(X)))


def grad_trace_AX(A):
    """f(X) = trace(A X)  ->  A^T"""
    return np.asarray(A, dtype=float).T


def f_trace_XtAX(A, X):
    X = np.asarray(X, dtype=float)
    return float(np.trace(X.T @ A @ X))


def grad_trace_XtAX(A, X):
    """f(X) = trace(X^T A X)  ->  (A + A^T) X"""
    A = np.asarray(A, dtype=float)
    return (A + A.T) @ np.asarray(X, dtype=float)


def f_aXb(a, X, b):
    return float(np.asarray(a) @ np.asarray(X) @ np.asarray(b))


def grad_aXb(a, b):
    """f(X) = a^T X b  ->  a b^T"""
    return np.outer(a, b).astype(float)


def f_AX_minus_B_sq(A, B, X):
    R = np.asarray(A) @ np.asarray(X) - np.asarray(B)
    return float(np.sum(R ** 2))


def grad_AX_minus_B_sq(A, B, X):
    """f(X) = ||AX - B||_F^2  ->  2 A^T (A X - B)"""
    A = np.asarray(A, dtype=float)
    return 2 * A.T @ (A @ np.asarray(X, dtype=float) - np.asarray(B, dtype=float))


def grad_det(X):
    """
    grad det X = det(X) * X^{-T}  neu X kha nghich  (3.6.10).
    Neu X suy bien, dung ma tran phan phu dai so (cofactor matrix).
    """
    X = np.asarray(X, dtype=float)
    n = X.shape[0]
    C = np.zeros_like(X)
    for i in range(n):
        for j in range(n):
            minor = np.delete(np.delete(X, i, axis=0), j, axis=1)
            C[i, j] = (-1) ** (i + j) * (np.linalg.det(minor) if n > 1 else 1.0)
    return C
