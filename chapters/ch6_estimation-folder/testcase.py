from __future__ import annotations

import pytest

from chapter6 import (
    bernoulli_map,
    bernoulli_mle,
    gaussian_mle,
    mean_confidence_interval,
    ols_linear,
    proportion_confidence_interval,
    sample_frequency,
    sample_mean,
    sample_std,
    sample_variance,
    variance_confidence_interval,
)


def test_sample_statistics_exact():
    data = [1, 2, 3]
    assert sample_mean(data) == pytest.approx(2.0)
    # chia n: ((1-2)^2+(2-2)^2+(3-2)^2)/3 = 2/3
    assert sample_variance(data, ddof=0) == pytest.approx(2 / 3)
    # chia n-1: 2/2 = 1
    assert sample_variance(data, ddof=1) == pytest.approx(1.0)
    assert sample_std(data, ddof=1) == pytest.approx(1.0)


def test_sample_frequency():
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
    # y = 1 + 2x
    intercept, slope = ols_linear([1, 2, 3], [3, 5, 7])
    assert intercept == pytest.approx(1.0)
    assert slope == pytest.approx(2.0)


def test_ols_hand_calculation():
    x = [1.0, 2.0, 3.0, 4.0]
    y = [2.0, 3.0, 5.0, 4.0]
    # x̄=2.5, ȳ=3.5 → b=4/5=0.8, a=3.5-0.8*2.5=1.5
    a, b = ols_linear(x, y)
    assert a == pytest.approx(1.5)
    assert b == pytest.approx(0.8)


def test_invalid_empty_data():
    with pytest.raises(ValueError):
        sample_mean([])
    with pytest.raises(ValueError):
        sample_variance([1.0], ddof=1)


def test_ols_rejects_constant_x():
    with pytest.raises(ValueError):
        ols_linear([2, 2, 2], [1, 2, 3])


def test_mle_and_map_bernoulli():
    data = [1, 1, 0, 1, 0]
    assert bernoulli_mle(data) == pytest.approx(0.6)
    # m=3, n=5, α=2, β=2 → (3+2-1)/(5+2+2-2) = 4/7
    assert bernoulli_map(data, alpha=2, beta=2) == pytest.approx(4 / 7)


def test_gaussian_mle_uses_n_denominator():
    mu, variance = gaussian_mle([1, 2, 3])
    assert mu == pytest.approx(2.0)
    assert variance == pytest.approx(2 / 3)


def test_map_rejects_boundary_mode():
    with pytest.raises(ValueError):
        bernoulli_map([1, 1, 1], alpha=1, beta=1)


def test_confidence_bounds():
    with pytest.raises(ValueError):
        mean_confidence_interval([1, 2, 3], confidence=1.0)
    with pytest.raises(ValueError):
        mean_confidence_interval([1, 2, 3], confidence=0.0)

