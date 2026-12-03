import math
import numpy as np
from scipy import stats, integrate

# ==============================================================================
# 4.1. XÁC SUẤT VÀ CÁC CÔNG THỨC XÁC SUẤT QUAN TRỌNG
# ==============================================================================

# 4.1.1. Tính chất cơ bản & hệ quả
def p_union(p_a: float, p_b: float, p_ab: float) -> float:
    """Công thức cộng: P(A U B) = P(A) + P(B) - P(A.B)"""
    return p_a + p_b - p_ab

def p_complement(p_a: float) -> float:
    """Công thức biến cố đối: P(A_ngang) = 1 - P(A)"""
    return 1.0 - p_a


# 4.1.2. Các công thức định nghĩa xác suất
def p_classical(m: int, n: int) -> float:
    """(1) Quan điểm cổ điển: P(A) = m / n"""
    if n <= 0:
        raise ValueError("n phải lớn hơn 0")
    return m / n

def p_geometric(m_a: float, m_omega: float) -> float:
    """(2) Quan điểm hình học: P(A) = m(A) / m(Omega)"""
    if m_omega <= 0:
        raise ValueError("m(Omega) phải lớn hơn 0")
    return m_a / m_omega

def p_statistical_approx(m_a: int, n: int) -> float:
    """(3) Quan điểm thống kê (tần suất): P(A) ≈ f(A) = m(A) / n"""
    if n <= 0:
        raise ValueError("n phải lớn hơn 0")
    return m_a / n


# 4.1.3. Xác suất có điều kiện, nhân, xác suất đầy đủ, Bayes, Bernoulli
def p_conditional(p_ab: float, p_a: float) -> float:
    """(4) Xác suất có điều kiện: P(B|A) = P(A.B) / P(A)"""
    if p_a == 0:
        raise ZeroDivisionError("P(A) phải khác 0")
    return p_ab / p_a

def p_multiplication(p_a: float, p_b_given_a: float) -> float:
    """(5) Công thức nhân: P(A.B) = P(A) * P(B|A)"""
    return p_a * p_b_given_a

def p_independent(p_a: float, p_b: float) -> float:
    """(6) Hai biến cố độc lập: P(A.B) = P(A) * P(B)"""
    return p_a * p_b

def p_total(p_aj: list[float], p_a_given_aj: list[float]) -> float:
    """(7) Công thức xác suất đầy đủ: P(A) = sum_j P(A_j) * P(A|A_j)"""
    return sum(pj * p_cond for pj, p_cond in zip(p_aj, p_a_given_aj))

def p_bayes(p_ak: float, p_a_given_ak: float, p_aj: list[float], p_a_given_aj: list[float]) -> float:
    """(8) Công thức Bayes: P(A_k|A) = [P(A_k) * P(A|A_k)] / P(A)"""
    denom = p_total(p_aj, p_a_given_aj)
    if denom == 0:
        raise ZeroDivisionError("P(A) = 0")
    return (p_ak * p_a_given_ak) / denom

def p_bernoulli(k: int, n: int, p: float) -> float:
    """(9) Công thức Bernoulli: P_k(n, p) = C_n^k * p^k * (1 - p)^(n - k)"""
    return math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k))

def most_likely_bernoulli(n: int, p: float):
    """Số thành công có khả năng nhất k* trong mô hình Bernoulli"""
    val = (n + 1) * p
    if val.is_integer():
        k = int(val)
        return [k - 1, k]
    return [math.floor(val)]


# ==============================================================================
# 4.2. ĐẠI LƯỢNG NGẪU NHIÊN VÀ CÁC SỐ ĐẶC TRƯNG
# ==============================================================================

# 4.2.3. Kỳ vọng, phương sai, độ lệch chuẩn, hệ số phân tán
def e_discrete(values: list[float], probs: list[float]) -> float:
    """(1) Kỳ vọng biến rời rạc: EX = sum(p_j * x_j)"""
    return sum(p * x for x, p in zip(values, probs))

def e_continuous(pdf_func, low: float = -np.inf, high: float = np.inf) -> float:
    """(1) Kỳ vọng biến liên tục: EX = integral_{-inf}^{inf} x * f(x) dx"""
    val, _ = integrate.quad(lambda x: x * pdf_func(x), low, high)
    return val

def e_phi_discrete(phi_func, values: list[float], probs: list[float]) -> float:
    """(2) Kỳ vọng hàm phi(X) rời rạc: E[phi(X)] = sum(p_j * phi(x_j))"""
    return sum(p * phi_func(x) for x, p in zip(values, probs))

def e_phi_continuous(phi_func, pdf_func, low: float = -np.inf, high: float = np.inf) -> float:
    """(2) Kỳ vọng hàm phi(X) liên tục: E[phi(X)] = integral phi(x) * f(x) dx"""
    val, _ = integrate.quad(lambda x: phi_func(x) * pdf_func(x), low, high)
    return val

def var_discrete(values: list[float], probs: list[float]) -> float:
    """(4)/(4a) Phương sai biến rời rạc: DX = EX^2 - (EX)^2"""
    ex = e_discrete(values, probs)
    ex2 = e_discrete([x ** 2 for x in values], probs)
    return ex2 - ex ** 2

def std_from_var(var_x: float) -> float:
    """Độ lệch chuẩn: sigma = sqrt(DX)"""
    return math.sqrt(var_x)

def coeff_of_variation(ex: float, var_x: float) -> float:
    """(6) Hệ số phân tán V(X) = (sqrt(DX) / |EX|) * 100 (%)"""
    if ex == 0:
        raise ZeroDivisionError("EX phải khác 0")
    return (math.sqrt(var_x) / abs(ex)) * 100.0


# ==============================================================================
# 4.3. CÁC MÔ HÌNH PHÂN PHỐI XÁC SUẤT QUAN TRỌNG
# ==============================================================================

# 4.3.1. Phân phối nhị thức B(n, p)
def binomial_pmf(k: int, n: int, p: float) -> float:
    """P(X = k) = C_n^k * p^k * (1 - p)^(n - k)"""
    return p_bernoulli(k, n, p)

def binomial_moments(n: int, p: float) -> tuple[float, float]:
    """(6) EX = n*p, DX = n*p*(1 - p)"""
    return n * p, n * p * (1.0 - p)

# 4.3.2. Phân phối siêu bội H(n, M, N)
def hypergeometric_pmf(k: int, n: int, M: int, N: int) -> float:
    """P(X = k) = [C_M^k * C_{N-M}^{n-k}] / C_N^n"""
    k0 = max(0, n + M - N)
    k_max = min(n, M)
    if k < k0 or k > k_max:
        return 0.0
    return (math.comb(M, k) * math.comb(N - M, n - k)) / math.comb(N, n)

def hypergeometric_moments(n: int, M: int, N: int) -> tuple[float, float]:
    """EX = n*p, DX = n*p*(1 - p)*(N - n)/(N - 1) với p = M/N"""
    p = M / N
    ex = n * p
    dx = n * p * (1.0 - p) * ((N - n) / (N - 1)) if N > 1 else 0.0
    return ex, dx

# 4.3.3. Phân phối phân loại (Categorical)
def categorical_prob_onehot(lambdas: list[float], one_hot_x: list[int]) -> float:
    """P(X = e_j) = prod_{i=1}^k lambda_i^{x_i}"""
    prob = 1.0
    for lam, xi in zip(lambdas, one_hot_x):
        prob *= lam ** xi
    return prob

# 4.3.3 (mục sau). Phân phối Poisson P(lambda)
def poisson_pmf(k: int, lam: float) -> float:
    """P(X = k) = (lam^k * e^{-lam}) / k!"""
    return (lam ** k) * math.exp(-lam) / math.factorial(k)

def poisson_moments(lam: float) -> tuple[float, float]:
    """EX = lam, DX = lam"""
    return lam, lam

def poisson_mode(lam: float):
    """Mốt của phân phối Poisson"""
    if float(lam).is_integer() and lam > 0:
        m = int(lam)
        return [m - 1, m]
    return [math.floor(lam)]

# 4.3.4. Phân phối chuẩn N(mu, sigma^2)
def normal_pdf(x: float, mu: float, sigma: float) -> float:
    """f(x) = [1 / (sigma * sqrt(2*pi))] * exp(-0.5 * ((x - mu) / sigma)^2)"""
    return stats.norm.pdf(x, loc=mu, scale=sigma)

def normal_cdf(x: float, mu: float = 0.0, sigma: float = 1.0) -> float:
    """F(x) hoặc Phi(x) khi mu=0, sigma=1"""
    return stats.norm.cdf(x, loc=mu, scale=sigma)

def laplace_phi0(x: float) -> float:
    """Hàm Laplace: Phi_0(x) = Phi(x) - 0.5"""
    return normal_cdf(x, 0.0, 1.0) - 0.5

def normal_prob_interval(alpha: float, beta: float, mu: float, sigma: float) -> float:
    """P(alpha <= X <= beta) = Phi((beta - mu)/sigma) - Phi((alpha - mu)/sigma)"""
    return normal_cdf((beta - mu) / sigma) - normal_cdf((alpha - mu) / sigma)

def normal_quantile(q_alpha: float) -> float:
    """Phân vị mức 1 - alpha: Phi(u(alpha)) = 1 - alpha (truyền vào 1 - alpha)"""
    return stats.norm.ppf(q_alpha)

# 4.3.5. Phân phối đều U[a, b]
def uniform_pdf(x: float, a: float, b: float) -> float:
    return 1.0 / (b - a) if a <= x <= b else 0.0

def uniform_cdf(x: float, a: float, b: float) -> float:
    if x <= a:
        return 0.0
    if x >= b:
        return 1.0
    return (x - a) / (b - a)

def uniform_moments(a: float, b: float) -> tuple[float, float]:
    """EX = (a + b) / 2, DX = (b - a)^2 / 12"""
    return (a + b) / 2.0, ((b - a) ** 2) / 12.0

# 4.3.6. Phân phối mũ Exp(lambda)
def exponential_pdf(x: float, lam: float) -> float:
    return lam * math.exp(-lam * x) if x > 0 else 0.0

def exponential_cdf(x: float, lam: float) -> float:
    return 1.0 - math.exp(-lam * x) if x > 0 else 0.0

def exponential_moments(lam: float) -> tuple[float, float]:
    """EX = 1 / lambda, DX = 1 / lambda^2"""
    return 1.0 / lam, 1.0 / (lam ** 2)

# 4.3.7. Phân phối Chi-bình phương & Student
def chisquare_cdf(x: float, df: int) -> float:
    return stats.chi2.cdf(x, df=df)

def chisquare_quantile(prob: float, df: int) -> float:
    return stats.chi2.ppf(prob, df=df)

def student_t_stat(x_bar: float, a: float, s: float, n: int) -> float:
    """t = [(x_bar - a) * sqrt(n - 1)] / s với n - 1 bậc tự do"""
    return ((x_bar - a) * math.sqrt(n - 1)) / s

def student_t_cdf(t_val: float, df: int) -> float:
    return stats.t.cdf(t_val, df=df)

# 4.3.8. Phân phối Beta(alpha, beta)
def beta_pdf(lam: float, alpha: float, beta: float) -> float:
    """p(lambda) = [Gamma(alpha + beta) / (Gamma(alpha)*Gamma(beta))] * lambda^(alpha-1) * (1 - lambda)^(beta-1)"""
    if not (0.0 <= lam <= 1.0):
        return 0.0
    return stats.beta.pdf(lam, a=alpha, b=beta)


# ==============================================================================
# 4.4. MỘT SỐ BẤT ĐẲNG THỨC QUAN TRỌNG
# ==============================================================================

def markov_upper_bound(ex: float, u: float) -> float:
    """(1) BĐT Markov (X >= 0, u > 0): P(X >= u) <= EX / u"""
    return ex / u

def chebyshev_upper_bound(var_x: float, u: float) -> float:
    """(2) BĐT Chebyshev (u > 0): P(|X - EX| >= u) <= Var(X) / u^2"""
    return var_x / (u ** 2)

def chebyshev_lower_bound_inner(var_x: float, u: float) -> float:
    """Cận dưới P(|X - EX| < u) >= 1 - Var(X) / u^2"""
    return 1.0 - (var_x / (u ** 2))


# ==============================================================================
# 4.5. VÉC TƠ NGẪU NHIÊN VÀ CÁC PHÂN PHỐI NHIỀU CHIỀU
# ==============================================================================

# 4.5.2. Hiệp phương sai & hệ số tương quan
def covariance(exy: float, ex: float, ey: float) -> float:
    """cov(X, Y) = E(X.Y) - EX * EY"""
    return exy - ex * ey

def correlation(cov_xy: float, var_x: float, var_y: float) -> float:
    """rho(X, Y) = cov(X, Y) / (sqrt(DX) * sqrt(DY))"""
    return cov_xy / (math.sqrt(var_x) * math.sqrt(var_y))

# 4.5.4a. Phân phối đa thức k chiều
def multinomial_pmf(r: list[int], n: int, probs: list[float]) -> float:
    """(*) P(X_1=r_1, ..., X_k=r_k) = [n! / (r_1! ... r_k!)] * prod(p_i^{r_i})"""
    if sum(r) != n:
        return 0.0
    coeff = math.factorial(n)
    prob_prod = 1.0
    for ri, pi in zip(r, probs):
        coeff //= math.factorial(ri)
        prob_prod *= pi ** ri
    return coeff * prob_prod

def multinomial_mean_vector(n: int, probs: list[float]) -> np.ndarray:
    """EX = (n*p_1, ..., n*p_k)"""
    return n * np.array(probs, dtype=float)

# 4.5.4b. Phân phối chuẩn n chiều N(mu, Sigma)
def multivariate_normal_pdf(x: np.ndarray, mu: np.ndarray, cov_matrix: np.ndarray) -> float:
    """f(x) = 1 / [(2*pi)^{n/2} * det(Sigma)^{1/2}] * exp(-0.5 * (x - mu)^T Sigma^{-1} (x - mu))"""
    return float(stats.multivariate_normal.pdf(x, mean=mu, cov=cov_matrix))

# 4.5.4c. Phân phối Dirichlet(alpha_1, ..., alpha_k)
def dirichlet_pdf(lambdas: list[float], alphas: list[float]) -> float:
    """p(lambda_1, ..., lambda_k) = [Gamma(sum alpha_i) / prod Gamma(alpha_i)] * prod lambda_i^{alpha_i - 1}"""
    if abs(sum(lambdas) - 1.0) > 1e-9 or any(l < 0 for l in lambdas):
        return 0.0
    return float(stats.dirichlet.pdf(lambdas, alpha=alphas))

# 4.5.5a. Véc tơ ngẫu nhiên rời rạc 2 chiều (X, Y)
def joint_discrete_stats(x_vals: list[float], y_vals: list[float], joint_p: np.ndarray) -> dict:
    """
    joint_p có shape (m, n): joint_p[i, j] = P(X = x_vals[i], Y = y_vals[j])
    Trả về EX, EY, E(XY), DX, DY, cov(X, Y), rho(X, Y)
    """
    p_x = joint_p.sum(axis=1)  # p_{i*}
    p_y = joint_p.sum(axis=0)  # p_{*j}
    x_arr = np.array(x_vals, dtype=float)
    y_arr = np.array(y_vals, dtype=float)

    ex = float(np.sum(p_x * x_arr))
    ey = float(np.sum(p_y * y_arr))
    ex2 = float(np.sum(p_x * (x_arr ** 2)))
    ey2 = float(np.sum(p_y * (y_arr ** 2)))
    exy = float(np.sum(joint_p * np.outer(x_arr, y_arr)))

    dx = ex2 - ex ** 2
    dy = ey2 - ey ** 2
    cov_xy = exy - ex * ey
    rho_xy = cov_xy / math.sqrt(dx * dy) if (dx > 0 and dy > 0) else 0.0

    return {
        "EX": ex,
        "EY": ey,
        "E(XY)": exy,
        "DX": dx,
        "DY": dy,
        "cov(X, Y)": cov_xy,
        "rho(X, Y)": rho_xy,
    }

def conditional_expectation_y_given_xi(i: int, y_vals: list[float], joint_p: np.ndarray) -> float:
    """E(Y | X = x_i) = (1 / p_{i*}) * sum_j p_{ij} * y_j"""
    p_i_star = float(joint_p[i, :].sum())
    if p_i_star == 0:
        raise ZeroDivisionError("P(X = x_i) = 0")
    y_arr = np.array(y_vals, dtype=float)
    return float(np.sum(joint_p[i, :] * y_arr)) / p_i_star