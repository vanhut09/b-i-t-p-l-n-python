# Prompt Log – Chapter 3: Matrix Calculus

## Source
The implementation follows the supplied *Math for Machine Learning* PDF, Chapter 3 (sections 3.1–3.7).

## Main prompt
"Implement Chapter 3 – Matrix Calculus in Python. Cover higher derivatives, Taylor and Maclaurin polynomials, partial derivatives, gradient, Hessian, stationary points and extrema, Jacobian, product rule, chain rule, common vector/matrix derivative formulas, numerical gradient and gradient checking. Use SymPy for symbolic calculations and NumPy for numerical matrix calculations. Include validation, documentation, unit tests, a specification, README and requirements file."

## Implementation decisions
- SymPy is used for exact symbolic differentiation, gradients, Hessians, Jacobians and one-/multi-variable Taylor polynomials.
- The vector-valued derivative matrix follows the course-note convention (variables × output components), which is the transpose of SymPy’s standard Jacobian.
- NumPy is used for numerical matrix formulas, Hessian eigenvalue classification and finite-difference gradients.
- Central differences are used for numerical gradient approximation because the chapter presents it as the more accurate common approximation.
- The two-variable extremum test uses `Delta = f_xx*f_yy - f_xy**2`.
- General-dimensional classification uses Hessian eigenvalues and returns `inconclusive` when the test is degenerate.
- Matrix derivative functions follow the formulas summarized in section 3.6 and its derivative table.

## Validation
Run:

```bash
python -m unittest -v testcase.py
```

The test suite checks symbolic differentiation, one- and multi-variable Taylor approximation, Hessian/Jacobian calculations, extrema classification, product/chain rules, matrix derivative formulas and numerical gradient checking. The current suite contains 25 tests.
