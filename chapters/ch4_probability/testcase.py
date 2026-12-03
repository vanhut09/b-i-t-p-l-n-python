import math
import unittest
import numpy as np
from scipy import stats, integrate

# Nhập các hàm đã viết ở phần trước (hoặc dán trực tiếp mã nguồn vào đây)
# ----------------------------------------------------------------------
# (Giả định các hàm p_union, p_complement, p_classical, v.v. đã được định nghĩa)

class TestChung4Formulas(unittest.TestCase):

    # ==========================================================================
    # 4.1. XÁC SUẤT VÀ CÁC CÔNG THỨC XÁC SUẤT QUAN TRỌNG
    # ==========================================================================

    # --- Công thức cộng: P(A U B) = P(A) + P(B) - P(A.B) ---
    def test_p_union_case1(self):
        """TC1: Hai biến cố xung khắc P(A.B) = 0"""
        self.assertAlmostEqual(p_union(0.3, 0.4, 0.0), 0.7)

    def test_p_union_case2(self):
        """TC2: Hai biến cố có giao nhau P(A.B) > 0"""
        self.assertAlmostEqual(p_union(0.5, 0.6, 0.2), 0.9)

    def test_p_union_case3(self):
        """TC3: Trường hợp biến cố A bao hàm B => P(A U B) = P(B)"""
        self.assertAlmostEqual(p_union(0.3, 0.7, 0.3), 0.7)

    # --- Công thức biến cố đối: P(A_ngang) = 1 - P(A) ---
    def test_p_complement_case1(self):
        """TC1: Xác suất thông thường"""
        self.assertAlmostEqual(p_complement(0.35), 0.65)

    def test_p_complement_case2(self):
        """TC2: Biến cố chắc chắn P(A) = 1"""
        self.assertAlmostEqual(p_complement(1.0), 0.0)

    def test_p_complement_case3(self):
        """TC3: Biến cố không thể P(A) = 0"""
        self.assertAlmostEqual(p_complement(0.0), 1.0)

    # --- (1) Định nghĩa cổ điển: P(A) = m / n ---
    def test_p_classical_case1(self):
        """TC1: Rút 1 quân bài đỏ từ bộ bài 52 lá"""
        self.assertAlmostEqual(p_classical(26, 52), 0.5)

    def test_p_classical_case2(self):
        """TC2: Tung con xúc xắc xuất hiện mặt 6 chấm"""
        self.assertAlmostEqual(p_classical(1, 6), 1/6)

    def test_p_classical_case3(self):
        """TC3: Trường hợp n <= 0 phải báo lỗi ValueError"""
        with self.assertRaises(ValueError):
            p_classical(2, 0)

    # --- (2) Định nghĩa hình học: P(A) = m(A) / m(Omega) ---
    def test_p_geometric_case1(self):
        """TC1: Độ dài khoảng [2, 5] trên đoạn [0, 10]"""
        self.assertAlmostEqual(p_geometric(3.0, 10.0), 0.3)

    def test_p_geometric_case2(self):
        """TC2: Diện tích hình tròn nội tiếp hình vuông"""
        # Square side 2 (area 4), Circle radius 1 (area pi)
        self.assertAlmostEqual(p_geometric(math.pi, 4.0), math.pi / 4.0)

    def test_p_geometric_case3(self):
        """TC3: m(Omega) <= 0 phải báo lỗi ValueError"""
        with self.assertRaises(ValueError):
            p_geometric(5.0, -2.0)

    # --- (3) Định nghĩa thống kê (tần suất): P(A) ≈ m(A) / n ---
    def test_p_statistical_approx_case1(self):
        """TC1: Đếm 52 lần xuất hiện trên 100 lần thử"""
        self.assertAlmostEqual(p_statistical_approx(52, 100), 0.52)

    def test_p_statistical_approx_case2(self):
        """TC2: Mẫu lớn n = 10000, m = 4982"""
        self.assertAlmostEqual(p_statistical_approx(4982, 10000), 0.4982)

    def test_p_statistical_approx_case3(self):
        """TC3: n <= 0 phải báo lỗi ValueError"""
        with self.assertRaises(ValueError):
            p_statistical_approx(10, -5)

    # --- (4) Xác suất có điều kiện: P(B|A) = P(A.B) / P(A) ---
    def test_p_conditional_case1(self):
        """TC1: Tính P(B|A) với P(AB)=0.2, P(A)=0.5"""
        self.assertAlmostEqual(p_conditional(0.2, 0.5), 0.4)

    def test_p_conditional_case2(self):
        """TC2: Khi A và B độc lập thì P(B|A) = P(B)"""
        p_a, p_b = 0.4, 0.3
        p_ab = p_a * p_b
        self.assertAlmostEqual(p_conditional(p_ab, p_a), 0.3)

    def test_p_conditional_case3(self):
        """TC3: Mẫu số P(A) = 0 phải báo lỗi ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            p_conditional(0.1, 0.0)

    # --- (5) Công thức nhân: P(A.B) = P(A) * P(B|A) ---
    def test_p_multiplication_case1(self):
        """TC1: P(A)=0.6, P(B|A)=0.5"""
        self.assertAlmostEqual(p_multiplication(0.6, 0.5), 0.3)

    def test_p_multiplication_case2(self):
        """TC2: Rút không hoàn lại 2 lá bài đỏ liên tiếp (26/52 * 25/51)"""
        self.assertAlmostEqual(p_multiplication(26/52, 25/51), (26*25)/(52*51))

    def test_p_multiplication_case3(self):
        """TC3: Một trong các xác suất bằng 0"""
        self.assertAlmostEqual(p_multiplication(0.0, 0.8), 0.0)

    # --- (6) Biến cố độc lập: P(A.B) = P(A) * P(B) ---
    def test_p_independent_case1(self):
        """TC1: Tung 2 đồng xu độc lập (0.5 * 0.5)"""
        self.assertAlmostEqual(p_independent(0.5, 0.5), 0.25)

    def test_p_independent_case2(self):
        """TC2: Hai linh kiện hoạt động độc lập (0.9 * 0.95)"""
        self.assertAlmostEqual(p_independent(0.9, 0.95), 0.855)

    def test_p_independent_case3(self):
        """TC3: Xác suất biên bằng 1"""
        self.assertAlmostEqual(p_independent(1.0, 0.7), 0.7)

    # --- (7) Công thức xác suất đầy đủ ---
    def test_p_total_case1(self):
        """TC1: Hệ 2 biến cố đầy đủ P(A1)=0.4, P(A2)=0.6"""
        p_aj = [0.4, 0.6]
        p_a_given_aj = [0.8, 0.5]
        # 0.4*0.8 + 0.6*0.5 = 0.32 + 0.30 = 0.62
        self.assertAlmostEqual(p_total(p_aj, p_a_given_aj), 0.62)

    def test_p_total_case2(self):
        """TC2: Ví dụ 2 trong slide (3 phân xưởng tỷ lệ 4:5:4)"""
        p_aj = [4/13, 5/13, 4/13]
        # Tỷ lệ loại 1 là 0.6; 0.7; 0.75 => Tỷ lệ không loại 1 là 0.4; 0.3; 0.25
        p_a_given_aj = [0.4, 0.3, 0.25]
        expected = (4*0.4 + 5*0.3 + 4*0.25) / 13  # (1.6 + 1.5 + 1.0)/13 = 4.1/13
        self.assertAlmostEqual(p_total(p_aj, p_a_given_aj), expected)

    def test_p_total_case3(self):
        """TC3: Hệ 3 biến cố có P(A|Aj) đồng nhất bằng k"""
        p_aj = [0.2, 0.3, 0.5]
        p_a_given_aj = [0.7, 0.7, 0.7]
        self.assertAlmostEqual(p_total(p_aj, p_a_given_aj), 0.7)

    # --- (8) Công thức Bayes ---
    def test_p_bayes_case1(self):
        """TC1: Bài toán xét nghiệm y khoa cơ bản"""
        p_aj = [0.01, 0.99]              # Có bệnh / Không bệnh
        p_a_given_aj = [0.95, 0.02]      # Dương tính khi có bệnh / khi không bệnh
        # P(Bệnh | Dương tính)
        res = p_bayes(p_aj[0], p_a_given_aj[0], p_aj, p_a_given_aj)
        expected = (0.01 * 0.95) / (0.01 * 0.95 + 0.99 * 0.02)
        self.assertAlmostEqual(res, expected)

    def test_p_bayes_case2(self):
        """TC2: Ví dụ 2 trong slide (Xác suất phế phẩm từ phân xưởng 1)"""
        p_aj = [4/13, 5/13, 4/13]
        p_a_given_aj = [0.4, 0.3, 0.25]  # Tỷ lệ sản phẩm không đạt loại 1
        # Tìm xác suất sp không đạt loại 1 thuộc về PX 1 (k=0)
        res = p_bayes(p_aj[0], p_a_given_aj[0], p_aj, p_a_given_aj)
        self.assertAlmostEqual(res, (4 * 0.4) / 4.1)

    def test_p_bayes_case3(self):
        """TC3: Mẫu số P(A) = 0 phải báo lỗi ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            p_bayes(0.5, 0.0, [0.5, 0.5], [0.0, 0.0])

    # --- (9) Công thức Bernoulli & Số thành công có khả năng nhất ---
    def test_p_bernoulli_case1(self):
        """TC1: Tung đồng xu 5 lần, tính P(k=3 thành công)"""
        self.assertAlmostEqual(p_bernoulli(3, 5, 0.5), 10 * 0.125 * 0.125)

    def test_p_bernoulli_case2(self):
        """TC2: k* không phải số nguyên (n=10, p=1/5 => (n+1)p = 2.2)"""
        # (10+1)*0.2 = 2.2 => k* = floor(2.2) = 2
        self.assertEqual(most_likely_bernoulli(10, 0.2), [2])

    def test_p_bernoulli_case3(self):
        """TC3: k* là số nguyên (n=9, p=0.5 => (n+1)p = 5.0)"""
        # (9+1)*0.5 = 5.0 => k* có 2 giá trị là 4 và 5
        self.assertEqual(most_likely_bernoulli(9, 0.5), [4, 5])


    # ==========================================================================
    # 4.2. ĐẠI LƯỢNG NGẪU NHIÊN VÀ CÁC SỐ ĐẶC TRƯNG
    # ==========================================================================

    # --- Kỳ vọng & Phương sai rời rạc ---
    def test_e_discrete_case1(self):
        """TC1: Kỳ vọng con xúc xắc cân đối (1..6)"""
        vals = [1, 2, 3, 4, 5, 6]
        probs = [1/6]*6
        self.assertAlmostEqual(e_discrete(vals, probs), 3.5)

    def test_e_discrete_case2(self):
        """TC2: Kỳ vọng biến ngẫu nhiên Ví dụ 5 (lãi đầu tư)"""
        vals = [-15, -10, 0, 10, 20, 30]
        probs = [0.05, 0.05, 0.1, 0.25, 0.45, 0.1]
        # EX = -0.75 - 0.5 + 0 + 2.5 + 9.0 + 3.0 = 13.25
        self.assertAlmostEqual(e_discrete(vals, probs), 13.25)

    def test_var_discrete_case3(self):
        """TC3: Phương sai của biến hằng số X = c (DX = 0)"""
        vals = [5, 5, 5]
        probs = [0.2, 0.5, 0.3]
        self.assertAlmostEqual(var_discrete(vals, probs), 0.0)

    # --- Kỳ vọng & Phương sai liên tục (qua quad) ---
    def test_e_continuous_case1(self):
        """TC1: Kỳ vọng phân phối đều U[0, 2] f(x)=0.5"""
        pdf = lambda x: 0.5 if 0 <= x <= 2 else 0.0
        self.assertAlmostEqual(e_continuous(pdf, 0, 2), 1.0)

    def test_e_continuous_case2(self):
        """TC2: Ví dụ 6 trong slide: f(x) = k*x*(30-x) trên [0, 30]"""
        # k = 1 / integral_0^30 x(30-x) dx = 1 / 4500
        k = 1 / 4500
        pdf = lambda x: k * x * (30 - x) if 0 <= x <= 30 else 0.0
        # EX = integral_0^30 x * k * x * (30-x) dx = 15.0
        self.assertAlmostEqual(e_continuous(pdf, 0, 30), 15.0)

    def test_e_phi_continuous_case3(self):
        """TC3: Tính EX^2 cho phân phối đều U[0, 2]"""
        pdf = lambda x: 0.5 if 0 <= x <= 2 else 0.0
        ex2 = e_phi_continuous(lambda x: x**2, pdf, 0, 2)
        # integral_0^2 0.5 * x^2 dx = 0.5 * 8 / 3 = 4/3
        self.assertAlmostEqual(ex2, 4/3)

    # --- Hệ số phân tán V(X) ---
    def test_coeff_of_variation_case1(self):
        """TC1: EX = 10, DX = 4 => sigma = 2 => V(X) = (2/10)*100 = 20%"""
        self.assertAlmostEqual(coeff_of_variation(10.0, 4.0), 20.0)

    def test_coeff_of_variation_case2(self):
        """TC2: EX mang giá trị âm EX = -5, DX = 9 => sigma = 3 => V(X) = (3/5)*100 = 60%"""
        self.assertAlmostEqual(coeff_of_variation(-5.0, 9.0), 60.0)

    def test_coeff_of_variation_case3(self):
        """TC3: EX = 0 phải báo lỗi ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            coeff_of_variation(0.0, 4.0)


    # ==========================================================================
    # 4.3. CÁC MÔ HÌNH PHÂN PHỐI XÁC SUẤT QUAN TRỌNG
    # ==========================================================================

    # --- 4.3.1. Phân phối nhị thức ---
    def test_binomial_case1(self):
        """TC1: Xác suất B(5, 0.6) có k=4 (Ví dụ 7)"""
        # P(X=4) = C_5^4 * 0.6^4 * 0.4^1 = 5 * 0.1296 * 0.4 = 0.2592
        self.assertAlmostEqual(binomial_pmf(4, 5, 0.6), 0.2592)

    def test_binomial_case2(self):
        """TC2: Kỳ vọng và phương sai B(100, 0.2)"""
        ex, dx = binomial_moments(100, 0.2)
        self.assertAlmostEqual(ex, 20.0)
        self.assertAlmostEqual(dx, 16.0)

    def test_binomial_case3(self):
        """TC3: Biên k = 0 thành công"""
        self.assertAlmostEqual(binomial_pmf(0, 4, 0.5), 0.0625)

    # --- 4.3.2. Phân phối siêu bội ---
    def test_hypergeometric_case1(self):
        """TC1: N=10, M=7, n=4, tính P(X=3) (Ví dụ 8)"""
        # P(X=3) = C_7^3 * C_3^1 / C_10^4 = (35 * 3) / 210 = 105/210 = 0.5
        self.assertAlmostEqual(hypergeometric_pmf(3, 4, 7, 10), 0.5)

    def test_hypergeometric_case2(self):
        """TC2: k ngoài khoảng hợp lệ [max(0, n+M-N), min(n, M)]"""
        self.assertEqual(hypergeometric_pmf(5, 4, 7, 10), 0.0)

    def test_hypergeometric_case3(self):
        """TC3: Mô ment N=100, M=20, n=10"""
        ex, dx = hypergeometric_moments(10, 20, 100)
        # p = 0.2 => EX = 2.0, DX = 10 * 0.2 * 0.8 * (90 / 99) = 1.6 * (90/99)
        self.assertAlmostEqual(ex, 2.0)
        self.assertAlmostEqual(dx, 1.6 * (90 / 99))

    # --- 4.3.3. Phân phối Poisson ---
    def test_poisson_case1(self):
        """TC1: Lambda = 3, tính P(X = 2)"""
        expected = (3**2 * math.exp(-3)) / 2
        self.assertAlmostEqual(poisson_pmf(2, 3.0), expected)

    def test_poisson_case2(self):
        """TC2: Mốt của Poisson với lambda = 3.5 (số không nguyên)"""
        self.assertEqual(poisson_mode(3.5), [3])

    def test_poisson_case3(self):
        """TC3: Mốt của Poisson với lambda = 4.0 (số nguyên)"""
        self.assertEqual(poisson_mode(4.0), [3, 4])

    # --- 4.3.4. Phân phối chuẩn ---
    def test_normal_case1(self):
        """TC1: Mật độ chuẩn chính tắc tại x = 0"""
        self.assertAlmostEqual(normal_pdf(0.0, 0.0, 1.0), 1.0 / math.sqrt(2 * math.pi))

    def test_normal_case2(self):
        """TC2: Quy tắc 3-sigma: P(mu - 3*sigma <= X <= mu + 3*sigma) ≈ 0.9973002"""
        p = normal_prob_interval(58, 82, 70, 4)  # Ví dụ 10: N(70, 16)
        self.assertAlmostEqual(p, 0.9973002039367398, places=5)

    def test_normal_case3(self):
        """TC3: Phân vị quantile u(0.025) = 1.96 (cho 1 - alpha = 0.975)"""
        self.assertAlmostEqual(normal_quantile(0.975), 1.959963984540054, places=4)

    # --- 4.3.5 & 4.3.6. Phân phối Đều & Mũ ---
    def test_uniform_case1(self):
        """TC1: U[2, 10] => EX = 6, DX = (8^2)/12 = 16/3"""
        ex, dx = uniform_moments(2, 10)
        self.assertAlmostEqual(ex, 6.0)
        self.assertAlmostEqual(dx, 16/3)

    def test_exponential_case2(self):
        """TC2: Mũ với lambda = 0.25 (Tuổi thọ TB = 4 năm) => P(X <= 1)"""
        # F(1) = 1 - e^(-0.25 * 1)
        self.assertAlmostEqual(exponential_cdf(1.0, 0.25), 1.0 - math.exp(-0.25))

    def test_exponential_case3(self):
        """TC3: Mũ x <= 0 thì CDF = 0, PDF = 0"""
        self.assertEqual(exponential_pdf(-1.0, 0.5), 0.0)
        self.assertEqual(exponential_cdf(-0.5, 0.5), 0.0)

    # --- 4.3.7 & 4.3.8. Chi-bình phương, Student & Beta ---
    def test_student_t_case1(self):
        """TC1: Tính thống kê t với x_bar=10, a=8, s=4, n=17"""
        # t = (10 - 8)*sqrt(16) / 4 = 2 * 4 / 4 = 2.0
        self.assertAlmostEqual(student_t_stat(10, 8, 4, 17), 2.0)

    def test_beta_case2(self):
        """TC2: Beta(1, 1) chính là phân phối đều U[0, 1] => PDF = 1.0"""
        self.assertAlmostEqual(beta_pdf(0.5, 1.0, 1.0), 1.0)

    def test_beta_case3(self):
        """TC3: Beta giá trị lambda nằm ngoài [0, 1] => PDF = 0.0"""
        self.assertEqual(beta_pdf(1.5, 2.0, 2.0), 0.0)


    # ==========================================================================
    # 4.4. MỘT SỐ BẤT ĐẲNG THỨC QUAN TRỌNG
    # ==========================================================================

    # --- 4.4.1. Bất đẳng thức Markov: P(X >= u) <= EX / u ---
    def test_markov_case1(self):
        """TC1: Ví dụ 13 (EX = 400 từ, u = 600 từ => P(X >= 600) <= 400/600 = 2/3)"""
        self.assertAlmostEqual(markov_upper_bound(400, 600), 2/3)

    def test_markov_case2(self):
        """TC2: EX = 10, u = 50 => Cận trên 0.2"""
        self.assertAlmostEqual(markov_upper_bound(10, 50), 0.2)

    def test_markov_case3(self):
        """TC3: u nhỏ hơn EX (u = 5, EX = 10) => Cận trên > 1 (vẫn đúng lý thuyết)"""
        self.assertAlmostEqual(markov_upper_bound(10, 5), 2.0)

    # --- 4.4.2. Bất đẳng thức Chebyshev ---
    def test_chebyshev_case1(self):
        """TC1: Ví dụ 14 (sigma = 8 => Var = 64, u = 20 => Cận trên 64/400 = 0.16)"""
        self.assertAlmostEqual(chebyshev_upper_bound(64, 20), 0.16)

    def test_chebyshev_case2(self):
        """TC2: Cận dưới P(|X - EX| < 20) >= 1 - 0.16 = 0.84 (84%)"""
        self.assertAlmostEqual(chebyshev_lower_bound_inner(64, 20), 0.84)

    def test_chebyshev_case3(self):
        """TC3: Var = 2, u = 1 => Cận trên = 2.0"""
        self.assertAlmostEqual(chebyshev_upper_bound(2, 1), 2.0)


    # ==========================================================================
    # 4.5. VÉC TƠ NGẪU NHIÊN VÀ CÁC PHÂN PHỐI NHIỀU CHIỀU
    # ==========================================================================

    # --- Hiệp phương sai & Hệ số tương quan ---
    def test_covariance_case1(self):
        """TC1: EXY = 64, EX = 9, EY = 8 (Ví dụ 16d) => cov(X, Y) = 64 - 72 = -8"""
        self.assertAlmostEqual(covariance(64, 9, 8), -8.0)

    def test_correlation_case2(self):
        """TC2: cov = 12, VarX = 16, VarY = 25 => rho = 12 / (4 * 5) = 0.6"""
        self.assertAlmostEqual(correlation(12, 16, 25), 0.6)

    def test_correlation_case3(self):
        """TC3: Tương quan hoàn hảo âm rho = -1.0"""
        self.assertAlmostEqual(correlation(-20, 16, 25), -1.0)

    # --- Phân phối đa thức k chiều ---
    def test_multinomial_case1(self):
        """TC1: Ví dụ 15 (n=3, probs=[0.5, 0.3, 0.2], r=[0, 1, 2])"""
        p = multinomial_pmf([0, 1, 2], 3, [0.5, 0.3, 0.2])
        # 3!/(0!1!2!) * 0.5^0 * 0.3^1 * 0.2^2 = 3 * 0.3 * 0.04 = 0.036
        self.assertAlmostEqual(p, 0.036)

    def test_multinomial_case2(self):
        """TC2: Tổng các r_i != n phải trả về 0.0"""
        self.assertEqual(multinomial_pmf([1, 1, 1], 5, [0.3, 0.3, 0.4]), 0.0)

    def test_multinomial_case3(self):
        """TC3: Véc tơ kỳ vọng EX = n * p"""
        np.testing.assert_array_almost_equal(
            multinomial_mean_vector(10, [0.2, 0.5, 0.3]),
            np.array([2.0, 5.0, 3.0])
        )

    # --- Bảng phân phối rời rạc 2 chiều (Ví dụ 16) ---
    def test_joint_discrete_stats_case1(self):
        """TC1: Kiểm thử bảng phân phối đồng thời Ví dụ 16 (Biến X)"""
        x_vals = [-10, 0, 10, 20]
        y_vals = [6, 8, 10]
        joint_p = np.array([
            [0.0, 0.0, 0.1],
            [0.0, 0.1, 0.1],
            [0.1, 0.3, 0.0],
            [0.1, 0.2, 0.0]
        ])
        res = joint_discrete_stats(x_vals, y_vals, joint_p)
        # EX = 9.0, DX = 170 - 81 = 89 => sqrt(89) ≈ 9.434
        self.assertAlmostEqual(res["EX"], 9.0)
        self.assertAlmostEqual(res["DX"], 89.0)

    def test_joint_discrete_stats_case2(self):
        """TC2: Kiểm thử bảng phân phối đồng thời Ví dụ 16 (Biến Y & Covariance)"""
        x_vals = [-10, 0, 10, 20]
        y_vals = [6, 8, 10]
        joint_p = np.array([
            [0.0, 0.0, 0.1],
            [0.0, 0.1, 0.1],
            [0.1, 0.3, 0.0],
            [0.1, 0.2, 0.0]
        ])
        res = joint_discrete_stats(x_vals, y_vals, joint_p)
        # EY = 8.0, E(XY) = 64.0 => cov(X, Y) = -8.0
        self.assertAlmostEqual(res["EY"], 8.0)
        self.assertAlmostEqual(res["E(XY)"], 64.0)
        self.assertAlmostEqual(res["cov(X, Y)"], -8.0)

    def test_conditional_expectation_case3(self):
        """TC3: Tính kỳ vọng có điều kiện E(Y | X = 10) (hàng i = 2)"""
        x_vals = [-10, 0, 10, 20]
        y_vals = [6, 8, 10]
        joint_p = np.array([
            [0.0, 0.0, 0.1],
            [0.0, 0.1, 0.1],
            [0.1, 0.3, 0.0],
            [0.1, 0.2, 0.0]
        ])
        # Tại X = 10 (hàng 2): p_{2*} = 0.1 + 0.3 + 0.0 = 0.4
        # E(Y | X = 10) = (0.1*6 + 0.3*8 + 0.0*10) / 0.4 = (0.6 + 2.4) / 0.4 = 7.5
        ey_given_x10 = conditional_expectation_y_given_xi(2, y_vals, joint_p)
        self.assertAlmostEqual(ey_given_x10, 7.5)


if __name__ == "__main__":
    unittest.main()