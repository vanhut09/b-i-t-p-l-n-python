# Chapter 3 – Matrix Calculus: Specification

## 1. Objective
Implement the mathematical methods introduced in Chapter 3 of *Math for Machine Learning*, using Python. The program must demonstrate symbolic differentiation, multivariable derivatives, matrix derivatives, extrema tests, and numerical gradient verification.

## 2. Scope

### 3.1 Single-variable approximation
- Compute higher-order derivatives.
- Construct Taylor and Maclaurin polynomials.
- Construct first- and second-order directional Taylor expansions for multivariable functions.

### 3.2 Multivariable functions
- Compute first and higher partial derivatives.
- Compute gradients and Hessian matrices.
- Find stationary points by solving the gradient equations.
- Classify stationary points using the Hessian; include the two-variable determinant test.

### 3.3–3.4 Derivatives of scalar- and vector-valued functions
- Compute the gradient of scalar-valued functions.
- Compute the derivative matrix of vector-valued functions using the course notes convention (variables × output components).

### 3.5 Differentiation rules
- Demonstrate the product rule for a dot product of vector functions.
- Demonstrate the chain rule through Jacobian multiplication.

### 3.6 Common matrix derivatives
Implement the chapter's formulas for:
- `a.T @ x` → `a`
- `A @ x` → Jacobian `A`
- `x.T @ A @ x` → `(A + A.T) @ x`
- `||x||_2^2` → `2x`
- `||A @ x - b||_2^2` → `2 A.T @ (A @ x - b)`
- `(a.T @ x)(x.T @ b)` → `(a b.T + b a.T) @ x`
- `trace(A @ X)` → `A.T`
- `a.T @ X @ b` → `a b.T`
- `||X||_F^2` → `2X`
- `trace(X.T @ A @ X)` → `(A + A.T) @ X`
- `||A @ X - B||_F^2` → `2 A.T @ (A @ X - B)`
- `det(X)` for invertible `X` → `det(X) X^{-T}`

### 3.7 Numerical gradient
- Approximate gradients using central finite differences.
- Compare analytical and numerical gradients and report the error.

## 3. Technical requirements
- Python 3.9 or later.
- Use SymPy for symbolic operations and NumPy for numerical matrix operations.
- Validate incompatible dimensions and invalid parameters with clear exceptions.
- Keep functions reusable and documented.

## 4. Acceptance criteria
- All unit tests in `testcase.py` pass.
- Symbolic results are simplified and matrix shapes are preserved.
- Numerical gradient checks pass within stated tolerances.
- The project can be run using the instructions in `README.md`.
