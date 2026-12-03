"""Test cho chap3.py. Chạy: python testcase.py  (hoặc pytest testcase.py)."""
import numpy as np
from chap3 import *

rng = np.random.default_rng(0)


def close(a, b, tol=1e-5):
    return np.allclose(a, b, atol=tol, rtol=tol)


# ---------- 3.1 ----------
def test_derivatives_basic():
    assert close(nth_derivative_sin(0.7, 3), -np.cos(0.7))
    assert close(nth_derivative_cos(0.7, 1), -np.sin(0.7))
    assert nth_derivative_power(2.0, 3, 2) == 12.0   # (x^3)'' = 6x
    assert nth_derivative_power(2.0, 3, 3) == 6.0
    assert nth_derivative_power(2.0, 3, 4) == 0.0


def test_taylor():
    assert abs(taylor_exp(1, 15) - np.e) < 1e-10
    assert abs(taylor_exp(0.5, 10) - np.exp(0.5)) < 1e-9
    assert abs(taylor_sin(1.0, 11) - np.sin(1.0)) < 1e-9
    d = [np.exp(1.0)] * 8   # tại t=1
    assert abs(taylor_approx(d, 1.0, 1.2, 7) - np.exp(1.2)) < 1e-8


def test_taylor_invalid():
    for bad in (lambda: taylor_approx([1.0], 0, 1, -1), lambda: taylor_approx([1.0], 0, 1, 3)):
        try:
            bad(); assert False
        except ValueError:
            pass


# ---------- 3.2 ----------
def test_stationary_points():
    assert classify_stationary_point(2 * np.eye(3)) == "min"       # VD5
    assert classify_stationary_point(-np.eye(2)) == "max"
    assert classify_stationary_point([[2, 0], [0, -2]]) == "saddle"  # VD6
    assert classify_stationary_point([[1, 0], [0, 0]]) == "unknown"
    assert classify_stationary_point_2d(2, 0, -2) == "saddle"
    assert classify_stationary_point_2d(2, 0, 2) == "min"
    assert classify_stationary_point_2d(-2, 0, -2) == "max"
    assert classify_stationary_point_2d(1, 1, 1) == "unknown"
    f = lambda v: v[0]**2 + v[1]**2 + v[2]**2 - 2 * v[2]
    assert abs(f(np.array([0., 0., 1.])) - (-1)) < 1e-12  # sách ghi -2 là nhầm


# ---------- 3.3 – 3.4 ----------
def test_vd7_grad_hessian():
    f = lambda v: v[0]**2 - 2 * v[0] * v[1] + 2 * v[1]**2
    x = np.array([1.5, -0.5])
    assert close(numerical_gradient(f, x), [2*x[0] - 2*x[1], 4*x[1] - 2*x[0]])
    assert close(numerical_hessian(f, x), [[2, -2], [-2, 4]], tol=1e-4)


def test_vd8_frobenius():
    X = np.array([[1., 2., 3.], [4., 5., 6.]])
    f = lambda M: np.sum(M**2)
    assert close(numerical_gradient(f, X), 2 * X)
    assert close(grad_frobenius_sq(X), 2 * X)


def test_vd9_jacobian():
    f = lambda v: np.array([v[0] + v[1], v[0] * v[1], v[0] - v[1]])
    x, y = 2.0, 3.0
    assert close(numerical_jacobian_T(f, [x, y]), [[1, y, 1], [1, x, -1]])


# ---------- 3.5 ----------
def test_vd10_product_rule():
    x, y = 1.7, 0.4
    Jf = np.array([[1, 1, 0], [0, 1, 1]], float)
    Jg = np.array([[1, 1, 0], [0, -1, 1]], float)
    fx = np.array([x, x + y, y]); gx = np.array([x, x - y, y])
    assert close(product_rule(Jf, Jg, fx, gx), [4 * x, 0])
    h = lambda v: (np.array([v[0], v[0] + v[1], v[1]]) @ np.array([v[0], v[0] - v[1], v[1]]))
    assert close(numerical_gradient(h, [x, y]), [4 * x, 0])


def test_vd11_chain_rule():
    Jf = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
    Jg = np.array([[1, 0], [0, 1], [1, -1]], float)
    expected = np.array([[1, -1], [1, 0], [0, 1]], float)
    assert close(chain_rule(Jf, Jg), expected)
    u = lambda v: np.array([v[1] + v[0], v[2] - v[0]])  # g(f(x,y,z)) = (y+x, z-x)
    assert close(numerical_jacobian_T(u, [1., 2., 3.]), expected)


def test_rule_shape_errors():
    for bad in (lambda: chain_rule(np.ones((2, 3)), np.ones((2, 2))),
                lambda: product_rule(np.ones((2, 3)), np.ones((2, 2)), np.ones(3), np.ones(3))):
        try:
            bad(); assert False
        except ValueError:
            pass


# ---------- 3.6 : so với numerical gradient ----------
def test_common_vector_functions():
    n = 4
    a, b, x = rng.normal(size=n), rng.normal(size=n), rng.normal(size=n)
    A = rng.normal(size=(n, n)); M = rng.normal(size=(5, n)); bb = rng.normal(size=5)
    assert check_gradient(lambda v: a @ v, lambda v: grad_linear(a), x)
    assert check_gradient(lambda v: v @ A @ v, lambda v: grad_quadratic(A, v), x)
    assert check_gradient(lambda v: np.sum((M @ v - bb)**2), lambda v: grad_norm_sq_Axb(M, v, bb), x)
    assert check_gradient(lambda v: (v @ a) * (v @ b), lambda v: grad_xa_xb(a, b, v), x)
    assert close(numerical_jacobian_T(lambda v: M @ v, x), grad_Ax(M))


def test_common_matrix_functions():
    m, n = 3, 4
    X = rng.normal(size=(m, n)); a = rng.normal(size=m); b = rng.normal(size=n)
    A = rng.normal(size=(m, m)); B = rng.normal(size=(m, n))
    P = rng.normal(size=(n, m))
    assert check_gradient(lambda M: np.trace(P @ M), lambda M: grad_trace_AX(P), X)
    assert check_gradient(lambda M: a @ M @ b, lambda M: grad_aXb(a, b), X)
    assert check_gradient(lambda M: np.trace(M.T @ A @ M), lambda M: grad_trace_XtAX(A, M), X)
    assert check_gradient(lambda M: np.sum((A @ M - B)**2), lambda M: grad_frobenius_AXB(A, M, B), X)


def test_det_gradient():
    X = rng.normal(size=(3, 3)) + 3 * np.eye(3)
    assert check_gradient(lambda M: np.linalg.det(M), grad_det, X, tol=1e-4)
    assert close(grad_det(np.array([[1., 2.], [2., 4.]])), np.zeros((2, 2)))   # suy biến
    try:
        grad_det(np.ones((2, 3))); assert False
    except ValueError:
        pass


def test_check_gradient_detects_wrong():
    x = np.array([1., 2.])
    assert not check_gradient(lambda v: v @ v, lambda v: 3 * v, x)


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("PASS", t.__name__)
    print("ALL TESTS PASSED")
