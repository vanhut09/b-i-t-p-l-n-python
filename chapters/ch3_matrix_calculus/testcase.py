"""Test cho chapter3.py. Chay: python testcase.py  (hoac: pytest testcase.py)"""
import math
import numpy as np
from chapter3 import *

rng = np.random.default_rng(0)


def close(a, b, tol=1e-6):
    return np.allclose(a, b, atol=tol, rtol=tol)


# ---- 3.1 dao ham cap cao & Taylor ----
def test_higher_derivatives():
    x = 0.7
    for n in range(6):
        assert close(nth_derivative_sin(x, n), [math.sin(x), math.cos(x), -math.sin(x), -math.cos(x)][n % 4])
        assert close(nth_derivative_cos(x, n), [math.cos(x), -math.sin(x), -math.cos(x), math.sin(x)][n % 4])
    assert nth_derivative_power(2.0, 3, 0) == 8.0
    assert nth_derivative_power(2.0, 3, 2) == 12.0   # 3*2*x
    assert nth_derivative_power(2.0, 3, 3) == 6.0
    assert nth_derivative_power(2.0, 3, 4) == 0.0
    assert close(nth_derivative_exp(1.0, 2.0, 3), math.log(2) ** 3 * 2)
    assert close(nth_derivative_reciprocal(1.0, 1.0, 2), 2 / 8)      # 2/(x+1)^3
    assert close(nth_derivative_ln(1.0, 1.0, 1), 0.5)                # 1/(x+1)
    assert close(nth_derivative_ln(1.0, 1.0, 2), -0.25)              # -1/(x+1)^2


def test_taylor():
    assert close(approx_e(15), math.e, 1e-10)
    assert close(maclaurin_exp(2.0, 20), math.exp(2.0), 1e-9)
    deriv = lambda k, t: nth_derivative_sin(t, k)
    assert close(taylor_polynomial(deriv, 0.0, 0.5, 9), math.sin(0.5), 1e-9)


# ---- 3.7 numerical gradient ----
def test_numerical_derivative_1d():
    f = lambda x: x ** 3
    assert abs(numerical_derivative_1d(f, 2.0) - 12) < 1e-4
    err_c = abs(numerical_derivative_1d(f, 2.0, 1e-3, "central") - 12)
    err_r = abs(numerical_derivative_1d(f, 2.0, 1e-3, "right") - 12)
    assert err_c < err_r   # sai so central nho hon


def test_numerical_hessian_jacobian():
    f = lambda x: x[0] ** 2 - 2 * x[0] * x[1] + 2 * x[1] ** 2
    assert close(numerical_hessian(f, [0.3, -1.2]), hessian_example7(), 1e-4)
    g = lambda v: np.array([v[0] + v[1], v[0] * v[1], v[0] - v[1]])
    assert close(numerical_jacobian(g, [2.0, 3.0]), jacobian_example9([2.0, 3.0]))


# ---- 3.2 cuc tri ----
def test_critical_points():
    assert classify_critical_point(np.diag([2, 2, 2])) == "min"          # VD5
    assert classify_critical_point(np.diag([-1, -3])) == "max"
    assert classify_critical_point(np.diag([2, -2])) == "saddle"         # VD6
    assert classify_critical_point(np.diag([1, 0])) == "inconclusive"
    assert classify_critical_point_2var(2, 0, -2) == "saddle"
    assert classify_critical_point_2var(2, 0, 2) == "min"
    assert classify_critical_point_2var(-2, 0, -2) == "max"
    assert classify_critical_point_2var(1, 1, 1) == "inconclusive"


# ---- 3.3 / 3.4 vi du trong giao trinh ----
def test_examples():
    f = lambda x: x[0] ** 2 - 2 * x[0] * x[1] + 2 * x[1] ** 2
    x = np.array([1.5, -0.5])
    assert close(gradient_example7(x), numerical_gradient(f, x))
    # VD8: f(X) = ||X||^2 -> 2X
    X = rng.normal(size=(2, 3))
    assert close(grad_frobenius_sq(X), numerical_gradient(f_frobenius_sq, X))


# ---- 3.5 quy tac tich & chuoi ----
def test_product_rule_vd10():
    # f = (x, x+y, y), g = (x, x-y, y)  -> grad(f^T g) = (4x, 0)
    x, y = 1.7, -0.4
    gf = np.array([[1, 1, 0], [0, 1, 1]], float)
    gg = np.array([[1, 1, 0], [0, -1, 1]], float)
    fv = np.array([x, x + y, y]); gv = np.array([x, x - y, y])
    assert close(product_rule_grad(gf, gg, fv, gv), [4 * x, 0])


def test_chain_rule_vd11():
    # f(x,y,z)=(y,z,x), g(x,y,z)=(x+z,y-z) -> u = (y+x, z-x)
    gf = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
    gg = np.array([[1, 0], [0, 1], [1, -1]], float)
    expected = np.array([[1, -1], [1, 0], [0, 1]], float)
    assert close(chain_rule_grad(gf, gg), expected)
    u = lambda v: np.array([v[1] + v[0], v[2] - v[0]])
    assert close(numerical_jacobian(u, [0.2, 0.5, -0.9]), expected)


# ---- 3.6 bang dao ham co ban (so voi numerical gradient) ----
def test_vector_derivatives():
    n, m = 4, 3
    x = rng.normal(size=n); a = rng.normal(size=n); b = rng.normal(size=n)
    A = rng.normal(size=(n, n)); Am = rng.normal(size=(m, n)); bm = rng.normal(size=m)

    assert check_gradient(f_norm_sq, grad_norm_sq, x)
    assert check_gradient(lambda v: f_linear(a, v), lambda v: grad_linear(a, v), x)
    assert check_gradient(lambda v: f_quadratic(A, v), lambda v: grad_quadratic(A, v), x)
    assert check_gradient(lambda v: f_affine_norm_sq(Am, bm, v),
                          lambda v: grad_affine_norm_sq(Am, bm, v), x)
    assert check_gradient(lambda v: f_product_linear(a, b, v),
                          lambda v: grad_product_linear(a, b, v), x)
    # f(x) = A x : Jacobian (n x m) = A^T
    assert close(numerical_jacobian(lambda v: Am @ v, x), grad_Ax(Am))
    # truong hop dac biet: A = I -> grad(x^T x) = 2x
    assert close(grad_quadratic(np.eye(n), x), 2 * x)


def test_matrix_derivatives():
    n, k = 3, 2
    A = rng.normal(size=(n, n)); X = rng.normal(size=(n, k))
    a = rng.normal(size=n); b = rng.normal(size=k)
    Am = rng.normal(size=(4, n)); B = rng.normal(size=(4, k))
    At = rng.normal(size=(k, n))   # trace(A X) voi A k x n, X n x k

    assert check_gradient(lambda M: f_trace_AX(At, M), lambda M: grad_trace_AX(At), X)
    assert check_gradient(lambda M: f_trace_XtAX(A, M), lambda M: grad_trace_XtAX(A, M), X)
    assert check_gradient(lambda M: f_aXb(a, M, b), lambda M: grad_aXb(a, b), X)
    assert check_gradient(lambda M: f_AX_minus_B_sq(Am, B, M),
                          lambda M: grad_AX_minus_B_sq(Am, B, M), X)
    # trace(X^T X) = ||X||_F^2 -> 2X
    assert close(grad_trace_XtAX(np.eye(n), X), 2 * X)


def test_det():
    X = rng.normal(size=(3, 3))
    d = np.linalg.det(X)
    assert close(grad_det(X), d * np.linalg.inv(X).T)
    assert check_gradient(lambda M: np.linalg.det(M), grad_det, X, tol=1e-4)
    # ma tran suy bien: det = 0 nhung gradient la ma tran phu dai so
    S = np.array([[1.0, 2.0], [2.0, 4.0]])
    assert close(grad_det(S), [[4, -2], [-2, 1]])


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"[PASS] {t.__name__}")
    print(f"\nAll {len(tests)} tests passed.")
