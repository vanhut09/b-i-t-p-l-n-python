"""Chapter 3 - Matrix Calculus for Machine Learning.

The module implements the main ideas from Chapter 3 of the supplied
Math for Machine Learning notes: Taylor approximation, partial derivatives,
gradients, Hessians, Jacobians, extrema, matrix derivatives and numerical
gradient checking.

Dependencies: numpy, sympy
"""
from __future__ import annotations

from typing import Callable, Iterable, Sequence
import numpy as np
import sympy as sp


# ---------------------------------------------------------------------------
# 3.1 Higher derivatives and Taylor approximation
# ---------------------------------------------------------------------------
def higher_derivative(expr, variable: sp.Symbol, order: int = 1):
    """Return the symbolic derivative of ``expr`` w.r.t. variable, order times."""
    if order < 0:
        raise ValueError("order must be >= 0")
    return sp.diff(expr, variable, order)


def taylor_polynomial(expr, variable: sp.Symbol, point, degree: int):
    """Build the Taylor polynomial of ``expr`` around ``variable = point``."""
    if degree < 0:
        raise ValueError("degree must be >= 0")
    return sp.simplify(sum(
        sp.diff(expr, variable, k).subs(variable, point)
        * (variable - point) ** k / sp.factorial(k)
        for k in range(degree + 1)
    ))


def maclaurin_polynomial(expr, variable: sp.Symbol, degree: int):
    """Taylor polynomial around zero."""
    return taylor_polynomial(expr, variable, 0, degree)


def multivariable_taylor(expr, variables: Sequence[sp.Symbol], point: Sequence,
                         direction: Sequence, degree: int = 2, step_symbol=None):
    """Taylor expansion of f(point + t*direction) through degree 1 or 2.

    This implements the directional form in section 3.7.2:
    f(x+t*y) = f(x) + t <grad f(x), y>
                + (t**2/2) y.T H(x) y + higher-order remainder.
    """
    if degree not in (0, 1, 2):
        raise ValueError("degree must be 0, 1, or 2")
    if not (len(variables) == len(point) == len(direction)):
        raise ValueError("variables, point and direction must have equal lengths")
    t = step_symbol if step_symbol is not None else sp.Symbol("t")
    substitutions = dict(zip(variables, point))
    value = sp.sympify(expr).subs(substitutions)
    if degree == 0:
        return sp.simplify(value)
    g = gradient(expr, variables).subs(substitutions)
    d = sp.Matrix(direction)
    result = value + t * (g.dot(d))
    if degree == 2:
        H = hessian(expr, variables).subs(substitutions)
        result += (t**2 / 2) * (d.T * H * d)[0]
    return sp.simplify(result)


# ---------------------------------------------------------------------------
# 3.2-3.4 Partial derivatives, gradient, Hessian and Jacobian
# ---------------------------------------------------------------------------
def partial_derivative(expr, variable: sp.Symbol, order: int = 1):
    """Compute a symbolic partial derivative."""
    return higher_derivative(expr, variable, order)


def gradient(expr, variables: Sequence[sp.Symbol]) -> sp.Matrix:
    """Gradient of a scalar-valued function (column vector)."""
    return sp.Matrix([sp.diff(expr, v) for v in variables])


def hessian(expr, variables: Sequence[sp.Symbol]) -> sp.Matrix:
    """Hessian matrix of a scalar-valued function."""
    return sp.hessian(expr, variables)


def jacobian(expressions: Sequence, variables: Sequence[sp.Symbol]) -> sp.Matrix:
    """Derivative matrix in the textbook convention (variables x outputs).

    The course notes write vector-valued derivatives with one gradient per
    output as columns, so this is the transpose of SymPy's standard Jacobian.
    """
    return sp.Matrix(expressions).jacobian(variables).T


# ---------------------------------------------------------------------------
# 3.2.4 Critical points and extrema
# ---------------------------------------------------------------------------
def critical_points(expr, variables: Sequence[sp.Symbol]):
    """Solve grad(f)=0 and return SymPy's solution list."""
    equations = [sp.Eq(sp.diff(expr, v), 0) for v in variables]
    return sp.solve(equations, list(variables), dict=True)


def classify_critical_point(expr, variables: Sequence[sp.Symbol], point: Sequence[float], tol=1e-9):
    """Classify a stationary point using Hessian eigenvalues.

    Returns one of: 'local minimum', 'local maximum', 'saddle point',
    or 'inconclusive'. This is a numerical second-order test.
    """
    if len(variables) != len(point):
        raise ValueError("variables and point must have the same length")
    H = np.array(hessian(expr, variables).subs(dict(zip(variables, point))), dtype=float)
    eigenvalues = np.linalg.eigvalsh(H)
    if np.all(eigenvalues > tol):
        return "local minimum"
    if np.all(eigenvalues < -tol):
        return "local maximum"
    if np.any(eigenvalues > tol) and np.any(eigenvalues < -tol):
        return "saddle point"
    return "inconclusive"


def classify_critical_point_2d(expr, x: sp.Symbol, y: sp.Symbol, point: Sequence[float], tol=1e-9):
    """Use Delta = f_xx*f_yy - f_xy**2 for a two-variable function."""
    if len(point) != 2:
        raise ValueError("point must contain exactly two coordinates")
    H = hessian(expr, [x, y]).subs({x: point[0], y: point[1]})
    A, B, C = float(H[0, 0]), float(H[0, 1]), float(H[1, 1])
    delta = A * C - B ** 2
    if delta < -tol:
        return "saddle point"
    if delta > tol and A > tol:
        return "local minimum"
    if delta > tol and A < -tol:
        return "local maximum"
    return "inconclusive"


# ---------------------------------------------------------------------------
# 3.5 Product rule and chain rule
# ---------------------------------------------------------------------------
def product_rule_gradient(f: Sequence, g: Sequence, variables: Sequence[sp.Symbol]) -> sp.Matrix:
    """Gradient of dot(f(x), g(x)) using the product rule.

    Both f and g are vector-valued expressions with equal lengths.
    """
    if len(f) != len(g):
        raise ValueError("f and g must have the same number of components")
    scalar_product = sum(fi * gi for fi, gi in zip(f, g))
    return gradient(sp.expand(scalar_product), variables)


def chain_rule_jacobian(outer_expressions: Sequence, inner_expressions: Sequence,
                        variables: Sequence[sp.Symbol], inner_variables: Sequence[sp.Symbol]) -> sp.Matrix:
    """Compute the composition derivative using the chapter convention.

    With derivatives stored as (input variables x output components), the
    chain rule is J_inner(x) @ J_outer(inner(x)).
    """
    if len(inner_expressions) != len(inner_variables):
        raise ValueError("inner_expressions and inner_variables must have equal lengths")
    J_inner = jacobian(inner_expressions, variables)
    J_outer = jacobian(outer_expressions, inner_variables)
    substitution = dict(zip(inner_variables, inner_expressions))
    return sp.simplify(J_inner * J_outer.subs(substitution))


# ---------------------------------------------------------------------------
# 3.6 Common matrix derivatives from the chapter
# ---------------------------------------------------------------------------
def grad_linear_vector(a: np.ndarray) -> np.ndarray:
    """For f(x)=a.T @ x, return grad f = a."""
    return np.asarray(a, dtype=float).reshape(-1)


def grad_linear_map(A: np.ndarray) -> np.ndarray:
    """For f(x)=A @ x, return the derivative matrix A.T (chapter convention)."""
    return np.asarray(A, dtype=float).T


def grad_quadratic(x: np.ndarray, A: np.ndarray) -> np.ndarray:
    """For f(x)=x.T @ A @ x, return (A + A.T) @ x."""
    x, A = np.asarray(x, dtype=float).reshape(-1), np.asarray(A, dtype=float)
    if A.shape != (x.size, x.size):
        raise ValueError("A must be square and match the size of x")
    return (A + A.T) @ x


def grad_squared_norm(x: np.ndarray) -> np.ndarray:
    """For f(x)=||x||_2^2, return 2x."""
    return 2.0 * np.asarray(x, dtype=float)


def grad_least_squares(A: np.ndarray, x: np.ndarray, b: np.ndarray) -> np.ndarray:
    """For f(x)=||A x-b||_2^2, return 2 A.T (A x-b)."""
    A, x, b = np.asarray(A, float), np.asarray(x, float).reshape(-1), np.asarray(b, float).reshape(-1)
    return 2.0 * A.T @ (A @ x - b)


def grad_bilinear_vector(a: np.ndarray, b: np.ndarray, x: np.ndarray) -> np.ndarray:
    """For f(x)=(a.T x)(x.T b), return (a b.T + b a.T) x."""
    a, b, x = (np.asarray(v, float).reshape(-1) for v in (a, b, x))
    return (np.outer(a, b) + np.outer(b, a)) @ x


def grad_trace_AX(A: np.ndarray) -> np.ndarray:
    """For f(X)=trace(A X), return A.T (assuming compatible square matrices)."""
    return np.asarray(A, dtype=float).T


def grad_aTXb(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """For f(X)=a.T X b, return a b.T."""
    a, b = np.asarray(a, float).reshape(-1), np.asarray(b, float).reshape(-1)
    return np.outer(a, b)


def grad_frobenius_norm_squared(X: np.ndarray) -> np.ndarray:
    """For f(X)=||X||_F^2=trace(X.T X), return 2X."""
    return 2.0 * np.asarray(X, dtype=float)


def grad_trace_XTAX(A: np.ndarray, X: np.ndarray) -> np.ndarray:
    """For f(X)=trace(X.T A X), return (A + A.T) X."""
    A, X = np.asarray(A, float), np.asarray(X, float)
    return (A + A.T) @ X


def grad_matrix_least_squares(A: np.ndarray, X: np.ndarray, B: np.ndarray) -> np.ndarray:
    """For f(X)=||A X-B||_F^2, return 2 A.T (A X-B)."""
    A, X, B = np.asarray(A, float), np.asarray(X, float), np.asarray(B, float)
    return 2.0 * A.T @ (A @ X - B)


def grad_determinant(X: np.ndarray) -> np.ndarray:
    """For invertible X, gradient of det(X) is det(X) * X^{-T}."""
    X = np.asarray(X, dtype=float)
    if X.ndim != 2 or X.shape[0] != X.shape[1]:
        raise ValueError("X must be a square matrix")
    if abs(np.linalg.det(X)) < 1e-12:
        raise ValueError("X must be invertible for this formula")
    return float(np.linalg.det(X)) * np.linalg.inv(X).T


# ---------------------------------------------------------------------------
# 3.7 Numerical gradient and gradient checking
# ---------------------------------------------------------------------------
def numerical_gradient(function: Callable[[np.ndarray], float], x: Iterable[float], step=1e-5):
    """Estimate gradient by the central-difference formula (O(step^2))."""
    if step <= 0:
        raise ValueError("step must be positive")
    x = np.asarray(x, dtype=float).reshape(-1)
    result = np.zeros_like(x)
    for i in range(x.size):
        delta = np.zeros_like(x)
        delta[i] = step
        result[i] = (function(x + delta) - function(x - delta)) / (2.0 * step)
    return result


def gradient_check(function: Callable[[np.ndarray], float], analytic_gradient: Callable[[np.ndarray], np.ndarray],
                   x: Iterable[float], step=1e-5, atol=1e-5, rtol=1e-4):
    """Compare analytical and numerical gradients; return a report dictionary."""
    x = np.asarray(x, dtype=float).reshape(-1)
    analytical = np.asarray(analytic_gradient(x), dtype=float).reshape(-1)
    numerical = numerical_gradient(function, x, step)
    if analytical.shape != numerical.shape:
        raise ValueError("analytic and numerical gradients must have the same shape")
    difference = np.linalg.norm(analytical - numerical)
    scale = max(1.0, np.linalg.norm(analytical), np.linalg.norm(numerical))
    passed = bool(np.allclose(analytical, numerical, atol=atol, rtol=rtol))
    return {
        "analytical": analytical,
        "numerical": numerical,
        "absolute_error": float(difference),
        "relative_error": float(difference / scale),
        "passed": passed,
    }


if __name__ == "__main__":
    x, y = sp.symbols("x y")
    f = x**2 - y**2
    print("Gradient:", gradient(f, [x, y]))
    print("Hessian:", hessian(f, [x, y]))
    print("Critical point classification:", classify_critical_point_2d(f, x, y, (0, 0)))

    A = np.array([[2.0, 1.0], [1.0, 3.0]])
    vector = np.array([1.0, -1.0])
    print("Quadratic gradient:", grad_quadratic(vector, A))

    report = gradient_check(lambda z: float(z @ z), lambda z: 2 * z, [1.0, 2.0])
    print("Gradient check:", report)
