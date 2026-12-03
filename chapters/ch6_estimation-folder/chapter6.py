"""
Chapter 6 – Đặc trưng mẫu và các phương pháp ước lượng
Cơ sở toán cho Machine Learning (một file duy nhất)

Nội dung:
  1. Đặc trưng mẫu: mean, variance, std, frequency
  2. Khoảng tin cậy: trung bình (t), tỷ lệ (Wald), phương sai (χ²)
  3. OLS: y = a + b x (công thức đóng)
  4. MLE / MAP: Bernoulli, Gaussian, MAP + Beta

Chạy demo:
  python chapter6.py

Chạy test (cần pytest):
  pytest -q chapter6.py
"""
from __future__ import annotations

from typing import Sequence, Tuple, Union

import numpy as np
from scipy.stats import chi2, norm, t

ArrayLike = Union[Sequence[float], np.ndarray]


# =============================================================================
# 1. Đặc trưng mẫu
# =============================================================================

def _as_sample(data: ArrayLike) -> np.ndarray:
    """Chuẩn hóa thành vector 1 chiều, hữu hạn, không rỗng."""
    x = np.asarray(data, dtype=float)
    if x.ndim != 1 or x.size == 0:
        raise ValueError("Dữ liệu phải là một dãy một chiều không rỗng.")
    if not np.all(np.isfinite(x)):
        raise ValueError("Dữ liệu không được chứa NaN hoặc vô cực.")
    return x


def sample_mean(data: ArrayLike) -> float:
    """Trung bình mẫu: x̄ = (1/n) Σ x_i."""
    x = _as_sample(data)
    return float(np.sum(x) / x.size)


def sample_variance(data: ArrayLike, ddof: int = 0) -> float:
    """Phương sai mẫu.

    ddof=0 → chia n (công thức giáo trình)
    ddof=1 → chia n−1 (ước lượng không chệch cho σ²)
    """
    if ddof not in (0, 1):
        raise ValueError("ddof chỉ nhận 0 hoặc 1.")
    x = _as_sample(data)
    n = x.size
    if n <= ddof:
        raise ValueError("Không đủ quan sát để tính phương sai với ddof đã chọn.")
    mean = np.sum(x) / n
    return float(np.sum((x - mean) ** 2) / (n - ddof))


def sample_std(data: ArrayLike, ddof: int = 1) -> float:
    """Độ lệch chuẩn mẫu = √(phương sai mẫu)."""
    return float(np.sqrt(sample_variance(data, ddof=ddof)))


def sample_frequency(successes: int, n: int) -> float:
    """Tần suất mẫu f(A) = m(A)/n."""
    if isinstance(successes, bool) or isinstance(n, bool):
        raise TypeError("successes và n phải là số nguyên, không phải bool.")
    if not isinstance(successes, (int, np.integer)) or not isinstance(n, (int, np.integer)):
        raise TypeError("successes và n phải là số nguyên.")
    if n <= 0 or successes < 0 or successes > n:
        raise ValueError("Cần n > 0 và 0 <= successes <= n.")
    return successes / n


# =============================================================================
# 2. Khoảng tin cậy
# =============================================================================

def _alpha(confidence: float) -> float:
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence phải nằm trong khoảng (0, 1).")
    return 1.0 - confidence


def mean_confidence_interval(
    data: ArrayLike, confidence: float = 0.95
) -> Tuple[float, float]:
    """KTC hai phía cho trung bình (σ chưa biết), phân phối Student-t.

    x̄ ± t_{1−α/2, n−1} · (S / √n),  S dùng ddof=1.
    """
    x = _as_sample(data)
    n = x.size
    if n < 2:
        raise ValueError("Cần ít nhất 2 quan sát để ước lượng KTC cho trung bình.")
    a = _alpha(confidence)
    mean = sample_mean(x)
    se = sample_variance(x, ddof=1) ** 0.5 / np.sqrt(n)
    margin = float(t.ppf(1 - a / 2, df=n - 1)) * se
    return float(mean - margin), float(mean + margin)


def proportion_confidence_interval(
    successes: int, n: int, confidence: float = 0.95
) -> Tuple[float, float]:
    """KTC Wald xấp xỉ chuẩn cho tỷ lệ p (mẫu lớn).

    p̂ ± z_{1−α/2} √(p̂(1−p̂)/n),  cắt về [0, 1].
    """
    a = _alpha(confidence)
    p_hat = sample_frequency(successes, n)
    z = float(norm.ppf(1 - a / 2))
    margin = z * np.sqrt(p_hat * (1.0 - p_hat) / n)
    return float(max(0.0, p_hat - margin)), float(min(1.0, p_hat + margin))


def variance_confidence_interval(
    data: ArrayLike, confidence: float = 0.95
) -> Tuple[float, float]:
    """KTC hai phía cho σ² (giả định tổng thể chuẩn).

    [(n−1)Ŝ² / χ²_{1−α/2},  (n−1)Ŝ² / χ²_{α/2}],  Ŝ² dùng ddof=1.
    """
    x = _as_sample(data)
    n = x.size
    if n < 2:
        raise ValueError("Cần ít nhất 2 quan sát để ước lượng KTC cho phương sai.")
    a = _alpha(confidence)
    s2 = sample_variance(x, ddof=1)
    df = n - 1
    lower = df * s2 / float(chi2.ppf(1 - a / 2, df))
    upper = df * s2 / float(chi2.ppf(a / 2, df))
    return float(lower), float(upper)


# =============================================================================
# 3. OLS – bình phương tối thiểu
# =============================================================================

def ols_linear(x: ArrayLike, y: ArrayLike) -> Tuple[float, float]:
    """Khớp y = a + b·x bằng OLS (phương trình chuẩn).

    b = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)²
    a = ȳ − b·x̄

    Returns
    -------
    (intercept, slope) = (a, b)
    """
    xv = np.asarray(x, dtype=float)
    yv = np.asarray(y, dtype=float)

    if xv.ndim != 1 or yv.ndim != 1:
        raise ValueError("x và y phải là dãy một chiều.")
    if xv.size != yv.size:
        raise ValueError("x và y phải cùng độ dài.")
    if xv.size < 2:
        raise ValueError("Cần ít nhất 2 quan sát để hồi quy tuyến tính.")
    if not np.all(np.isfinite(xv)) or not np.all(np.isfinite(yv)):
        raise ValueError("Dữ liệu không được chứa NaN hoặc vô cực.")

    n = xv.size
    x_mean = float(np.sum(xv) / n)
    y_mean = float(np.sum(yv) / n)
    dx = xv - x_mean
    ss_xx = float(np.sum(dx ** 2))
    if ss_xx == 0.0:
        raise ValueError("Không thể hồi quy khi mọi giá trị x đều giống nhau.")
    ss_xy = float(np.sum(dx * (yv - y_mean)))
    slope = ss_xy / ss_xx
    intercept = y_mean - slope * x_mean
    return float(intercept), float(slope)


# =============================================================================
# 4. MLE và MAP
# =============================================================================

def bernoulli_mle(data: ArrayLike) -> float:
    """MLE của p trong Bernoulli: p̂ = m/n."""
    x = np.asarray(data)
    if x.ndim != 1 or x.size == 0:
        raise ValueError("data phải là dãy một chiều không rỗng.")
    if not np.all(np.isin(x, [0, 1])):
        raise ValueError("data phải chỉ gồm 0 và 1.")
    return float(np.mean(x.astype(float)))


def bernoulli_map(
    data: ArrayLike, alpha: float = 1.0, beta: float = 1.0
) -> float:
    """MAP cho p Bernoulli, tiên nghiệm Beta(α, β).

    Mode hậu nghiệm (khi duy nhất trong (0,1)):
        (m + α − 1) / (n + α + β − 2)
    """
    x = np.asarray(data)
    if x.ndim != 1 or x.size == 0:
        raise ValueError("data phải là dãy một chiều không rỗng.")
    if not np.all(np.isin(x, [0, 1])):
        raise ValueError("data phải chỉ gồm 0 và 1.")
    if not np.isfinite(alpha) or not np.isfinite(beta) or alpha <= 0 or beta <= 0:
        raise ValueError("alpha và beta phải là số dương hữu hạn.")

    m = int(np.sum(x))
    n = int(x.size)
    a_post = m + alpha
    b_post = n - m + beta
    if a_post <= 1 or b_post <= 1:
        raise ValueError(
            "Mode hậu nghiệm không nằm duy nhất trong (0, 1); "
            "kiểm tra alpha, beta và dữ liệu."
        )
    return float((a_post - 1) / (a_post + b_post - 2))


def gaussian_mle(data: ArrayLike) -> Tuple[float, float]:
    """MLE cho N(μ, σ²): (μ̂, σ̂²) với σ̂² chia n."""
    x = np.asarray(data, dtype=float)
    if x.ndim != 1 or x.size == 0:
        raise ValueError("data phải là dãy một chiều không rỗng.")
    if not np.all(np.isfinite(x)):
        raise ValueError("data phải hữu hạn (không NaN/inf).")
    n = x.size
    mu = float(np.sum(x) / n)
    sigma2 = float(np.sum((x - mu) ** 2) / n)
    return mu, sigma2


# =============================================================================
# Demo
# =============================================================================

def main() -> None:
    data = [4.8, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0]

    print("=== ĐẶC TRƯNG MẪU ===")
    print(f"Dữ liệu: {data}")
    print(f"Trung bình:              {sample_mean(data):.6f}")
    print(f"Phương sai (chia n):     {sample_variance(data, ddof=0):.6f}")
    print(f"Phương sai (chia n-1):   {sample_variance(data, ddof=1):.6f}")
    print(f"Độ lệch chuẩn (n-1):     {sample_std(data, ddof=1):.6f}")
    print(f"Tần suất 18/20:          {sample_frequency(18, 20):.6f}")

    print("\n=== KHOẢNG TIN CẬY 95% ===")
    print(f"Trung bình:  {mean_confidence_interval(data)}")
    print(f"Tỷ lệ 18/20: {proportion_confidence_interval(18, 20)}")
    print(f"Phương sai:  {variance_confidence_interval(data)}")

    print("\n=== OLS: y = a + b x ===")
    a, b = ols_linear([1, 2, 3, 4], [2, 3, 5, 4])
    print(f"Mô hình ước lượng: y = {a:.6f} + {b:.6f} x")

    print("\n=== MLE / MAP ===")
    bern = [1, 1, 0, 1, 0]
    print(f"Bernoulli data: {bern}")
    print(f"MLE p̂:               {bernoulli_mle(bern):.6f}")
    print(f"MAP p̂ (Beta(2,2)):   {bernoulli_map(bern, alpha=2, beta=2):.6f}")
    mu, s2 = gaussian_mle([1, 2, 3])
    print(f"Gaussian MLE: μ̂ = {mu:.6f}, σ̂² = {s2:.6f}")


# =============================================================================
# Pytest (chạy: pytest -q chapter6.py)
# =============================================================================

def test_sample_statistics_exact():
    import pytest

    data = [1, 2, 3]
    assert sample_mean(data) == pytest.approx(2.0)
    assert sample_variance(data, ddof=0) == pytest.approx(2 / 3)
    assert sample_variance(data, ddof=1) == pytest.approx(1.0)
    assert sample_std(data, ddof=1) == pytest.approx(1.0)


def test_sample_frequency():
    import pytest

    assert sample_frequency(8, 10) == pytest.approx(0.8)
    with pytest.raises(ValueError):
        sample_frequency(11, 10)
    with pytest.raises(TypeError):
        sample_frequency(True, 10)  # type: ignore[arg-type]


def test_mean_interval_contains_sample_mean():
    data = [2, 4, 6, 8, 10]
    low, high = mean_confidence_interval(data, confidence=0.95)
    assert low < sample_mean(data) < high
    assert high - low > 0


def test_proportion_interval():
    low, high = proportion_confidence_interval(80, 100, confidence=0.95)
    assert 0 <= low < 0.8 < high <= 1


def test_variance_interval():
    data = [1, 2, 3, 4, 5]
    low, high = variance_confidence_interval(data)
    s2 = sample_variance(data, ddof=1)
    assert 0 < low < s2 < high


def test_ols_exact_line():
    import pytest

    intercept, slope = ols_linear([1, 2, 3], [3, 5, 7])
    assert intercept == pytest.approx(1.0)
    assert slope == pytest.approx(2.0)


def test_ols_hand_calculation():
    import pytest

    a, b = ols_linear([1.0, 2.0, 3.0, 4.0], [2.0, 3.0, 5.0, 4.0])
    assert a == pytest.approx(1.5)
    assert b == pytest.approx(0.8)


def test_invalid_empty_data():
    import pytest

    with pytest.raises(ValueError):
        sample_mean([])
    with pytest.raises(ValueError):
        sample_variance([1.0], ddof=1)


def test_ols_rejects_constant_x():
    import pytest

    with pytest.raises(ValueError):
        ols_linear([2, 2, 2], [1, 2, 3])


def test_mle_and_map_bernoulli():
    import pytest

    data = [1, 1, 0, 1, 0]
    assert bernoulli_mle(data) == pytest.approx(0.6)
    assert bernoulli_map(data, alpha=2, beta=2) == pytest.approx(4 / 7)


def test_gaussian_mle_uses_n_denominator():
    import pytest

    mu, variance = gaussian_mle([1, 2, 3])
    assert mu == pytest.approx(2.0)
    assert variance == pytest.approx(2 / 3)


def test_map_rejects_boundary_mode():
    import pytest

    with pytest.raises(ValueError):
        bernoulli_map([1, 1, 1], alpha=1, beta=1)


def test_confidence_bounds():
    import pytest

    with pytest.raises(ValueError):
        mean_confidence_interval([1, 2, 3], confidence=1.0)
    with pytest.raises(ValueError):
        mean_confidence_interval([1, 2, 3], confidence=0.0)


if __name__ == "__main__":
    main

