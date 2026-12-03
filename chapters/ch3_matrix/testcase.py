"""Unit tests for Chapter 3 - Matrix Calculus."""
import unittest
import numpy as np
import sympy as sp

from chapter3 import (
    higher_derivative, taylor_polynomial, maclaurin_polynomial, multivariable_taylor,
    partial_derivative, gradient, hessian, jacobian,
    classify_critical_point, classify_critical_point_2d,
    product_rule_gradient, chain_rule_jacobian,
    grad_linear_vector, grad_linear_map, grad_quadratic,
    grad_squared_norm, grad_least_squares, grad_bilinear_vector,
    grad_trace_AX, grad_aTXb, grad_frobenius_norm_squared,
    grad_trace_XTAX, grad_matrix_least_squares, grad_determinant,
    numerical_gradient, gradient_check,
)


class TestChapter3(unittest.TestCase):
    def setUp(self):
        self.x, self.y, self.z = sp.symbols("x y z")

    def test_higher_derivative(self):
        self.assertEqual(higher_derivative(sp.sin(self.x), self.x, 2), -sp.sin(self.x))

    def test_taylor_polynomial(self):
        self.assertEqual(sp.expand(taylor_polynomial(sp.exp(self.x), self.x, 0, 3)),
                         1 + self.x + self.x**2 / 2 + self.x**3 / 6)

    def test_maclaurin(self):
        self.assertEqual(sp.expand(maclaurin_polynomial(self.x**3, self.x, 2)), 0)

    def test_multivariable_taylor(self):
        result = multivariable_taylor(self.x**2 + self.y**2, [self.x,self.y], [1,2], [1,1], 2)
        t = sp.Symbol("t")
        self.assertEqual(sp.expand(result), 5 + 6*t + 2*t**2)

    def test_partial_derivative(self):
        f = self.x**2 * self.y + 3 * self.y**2
        self.assertEqual(partial_derivative(f, self.x), 2 * self.x * self.y)

    def test_gradient(self):
        self.assertEqual(gradient(self.x**2 + self.x * self.y, [self.x, self.y]),
                         sp.Matrix([2*self.x+self.y, self.x]))

    def test_hessian(self):
        self.assertEqual(hessian(self.x**2 + 3*self.x*self.y + 2*self.y**2, [self.x, self.y]),
                         sp.Matrix([[2, 3], [3, 4]]))

    def test_jacobian(self):
        J = jacobian([self.x+self.y, self.x*self.y], [self.x, self.y])
        self.assertEqual(J, sp.Matrix([[1, self.y], [1, self.x]]))

    def test_classify_minimum(self):
        self.assertEqual(classify_critical_point(self.x**2+self.y**2, [self.x,self.y], [0,0]),
                         "local minimum")

    def test_classify_saddle(self):
        self.assertEqual(classify_critical_point_2d(self.x**2-self.y**2, self.x,self.y,[0,0]),
                         "saddle point")

    def test_product_rule(self):
        result = product_rule_gradient([self.x, self.y], [self.x, -self.y], [self.x, self.y])
        self.assertEqual(result, sp.Matrix([2*self.x, -2*self.y]))

    def test_chain_rule(self):
        # inner=(x+y, x-y), outer=(u+v, u*v)
        u, v = sp.symbols("u v")
        result = chain_rule_jacobian([u+v, u*v], [self.x+self.y, self.x-self.y],
                                     [self.x,self.y], [u,v])
        direct = jacobian([2*self.x, self.x**2-self.y**2], [self.x,self.y])
        self.assertEqual(result, direct)

    def test_linear_vector_gradient(self):
        np.testing.assert_allclose(grad_linear_vector([2, -1]), [2, -1])

    def test_linear_map_jacobian(self):
        A = np.array([[1, 2], [3, 4]])
        np.testing.assert_allclose(grad_linear_map(A), A.T)

    def test_quadratic_gradient(self):
        A = np.array([[2, 1], [0, 3]])
        x = np.array([1, 2])
        np.testing.assert_allclose(grad_quadratic(x, A), (A+A.T) @ x)

    def test_squared_norm_gradient(self):
        np.testing.assert_allclose(grad_squared_norm([1, -2]), [2, -4])

    def test_least_squares_gradient(self):
        A = np.array([[1., 2.], [3., 4.]])
        x = np.array([1., 0.])
        b = np.array([1., 1.])
        np.testing.assert_allclose(grad_least_squares(A,x,b), 2*A.T@(A@x-b))

    def test_bilinear_gradient(self):
        a, b, x = np.array([1.,2.]), np.array([3.,4.]), np.array([2.,1.])
        np.testing.assert_allclose(grad_bilinear_vector(a,b,x),
                                   (np.outer(a,b)+np.outer(b,a))@x)

    def test_matrix_trace_gradients(self):
        A = np.array([[1.,2.],[3.,4.]])
        np.testing.assert_allclose(grad_trace_AX(A), A.T)
        np.testing.assert_allclose(grad_aTXb([1,2],[3,4]), [[3,4],[6,8]])

    def test_frobenius_gradient(self):
        X = np.array([[1.,2.],[3.,4.]])
        np.testing.assert_allclose(grad_frobenius_norm_squared(X), 2*X)

    def test_trace_xtax_gradient(self):
        A = np.array([[2.,1.],[0.,3.]])
        X = np.array([[1.,2.],[3.,4.]])
        np.testing.assert_allclose(grad_trace_XTAX(A,X), (A+A.T)@X)

    def test_matrix_least_squares_gradient(self):
        A = np.array([[1.,2.],[3.,4.]])
        X = np.eye(2)
        B = np.ones((2,2))
        np.testing.assert_allclose(grad_matrix_least_squares(A,X,B), 2*A.T@(A@X-B))

    def test_determinant_gradient(self):
        X = np.array([[2.,0.],[0.,3.]])
        np.testing.assert_allclose(grad_determinant(X), np.array([[3.,0.],[0.,2.]]))

    def test_numerical_gradient(self):
        result = numerical_gradient(lambda v: v[0]**2 + 3*v[1]**2, [2.,1.])
        np.testing.assert_allclose(result, [4.,6.], atol=1e-6)

    def test_gradient_check(self):
        report = gradient_check(lambda v: float(v @ v), lambda v: 2*v, [1.,2.])
        self.assertTrue(report["passed"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
