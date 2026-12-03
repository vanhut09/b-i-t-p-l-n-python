# SPECS – CHAPTER 6: Đặc trưng mẫu và các phương pháp ước lượng

## 1. Phạm vi

Triển khai nội dung Chương 6 (đặc trưng mẫu, khoảng tin cậy, OLS, MLE, MAP) theo tài liệu *Cơ sở toán cho Machine Learning*:

| Module | Nội dung |
|--------|----------|
| `statistics.py` | Trung bình, phương sai, độ lệch chuẩn, tần suất mẫu |
| `estimation.py` | KTC cho trung bình, tỷ lệ, phương sai |
| `regression.py` | Hồi quy tuyến tính OLS một biến |
| `mle_map.py` | MLE Bernoulli & Gaussian; MAP Bernoulli + Beta |
| `main.py` | Demo chạy toàn bộ chức năng |

**Thư viện:** NumPy (tính toán), SciPy (quantile t / χ² / N(0,1) cho KTC), Pytest (kiểm thử).  
SciPy chỉ dùng để tra phân vị phân phối chuẩn/t/χ² – không thay thế công thức ước lượng.

---

## 2. Đặc trưng mẫu (`statistics.py`)

### `sample_mean(data) -> float`
- **Công thức:** \(\bar{x} = \dfrac{1}{n}\sum_{i=1}^{n} x_i\)
- **Đầu vào:** dãy số 1 chiều, không rỗng, hữu hạn
- **Ngoại lệ:** `ValueError` nếu rỗng / không 1 chiều / có NaN–inf

### `sample_variance(data, ddof=0) -> float`
- **Công thức:** \(S^2 = \dfrac{1}{n-\mathrm{ddof}}\sum_{i=1}^{n}(x_i-\bar{x})^2\)
  - `ddof=0`: chia \(n\) (công thức trong giáo trình)
  - `ddof=1`: chia \(n-1\) (ước lượng không chệch cho \(\sigma^2\))
- **Ngoại lệ:** `ValueError` nếu `ddof ∉ {0,1}` hoặc \(n \le \mathrm{ddof}\)

### `sample_std(data, ddof=1) -> float`
- \(S = \sqrt{S^2}\) với cùng `ddof`

### `sample_frequency(successes, n) -> float`
- **Công thức:** \(f(A) = m(A)/n\)
- **Điều kiện:** `n > 0`, `0 ≤ successes ≤ n`, cả hai là số nguyên (không phải bool)
- **Ngoại lệ:** `TypeError` / `ValueError`

---

## 3. Khoảng tin cậy (`estimation.py`)

### `mean_confidence_interval(data, confidence=0.95) -> (low, high)`
- **Công thức (σ chưa biết):**  
  \(\bar{x} \pm t_{1-\alpha/2,\,n-1}\cdot\dfrac{S}{\sqrt{n}}\)  
  với \(S\) dùng `ddof=1`, \(\alpha = 1 - \mathrm{confidence}\)
- Cần \(n \ge 2\)

### `proportion_confidence_interval(successes, n, confidence=0.95) -> (low, high)`
- **Công thức Wald:**  
  \(\hat{p} \pm z_{1-\alpha/2}\sqrt{\hat{p}(1-\hat{p})/n}\)
- Kết quả cắt về \([0,1]\); phù hợp mẫu lớn

### `variance_confidence_interval(data, confidence=0.95) -> (low, high)`
- **Công thức (tổng thể chuẩn):**  
  \(\left[\dfrac{(n-1)\hat{S}^2}{\chi^2_{1-\alpha/2,\,n-1}},\;\dfrac{(n-1)\hat{S}^2}{\chi^2_{\alpha/2,\,n-1}}\right]\)
- \(\hat{S}^2\) dùng `ddof=1`; cần \(n \ge 2\)

`confidence` phải thuộc \((0,1)\).

---

## 4. OLS (`regression.py`)

### `ols_linear(x, y) -> (intercept, slope)`
- **Mô hình:** \(y = a + bx\)
- **Công thức đóng (phương trình chuẩn):**
  \[
  b = \frac{\sum(x_i-\bar{x})(y_i-\bar{y})}{\sum(x_i-\bar{x})^2},\quad
  a = \bar{y} - b\bar{x}
  \]
- **Điều kiện:** hai dãy 1 chiều cùng độ dài, \(n \ge 2\), \(x\) không hằng số
- **Trả về:** `(a, b)` = `(intercept, slope)`
- **Ngoại lệ:** `ValueError` khi kích thước sai / x hằng / có NaN–inf

---

## 5. MLE và MAP (`mle_map.py`)

### `bernoulli_mle(data) -> float`
- \(\hat{p} = m/n\) với \(m =\) số quan sát bằng 1
- `data` chỉ gồm 0 và 1

### `gaussian_mle(data) -> (mu_hat, sigma2_hat)`
- \(\hat{\mu} = \bar{x}\)
- \(\hat{\sigma}^2 = \dfrac{1}{n}\sum(x_i-\bar{x})^2\) (**chia n**, đúng MLE)

### `bernoulli_map(data, alpha=1.0, beta=1.0) -> float`
- Tiên nghiệm \(\mathrm{Beta}(\alpha,\beta)\), mode hậu nghiệm:
  \[
  \hat{p}_{\mathrm{MAP}} = \frac{m+\alpha-1}{n+\alpha+\beta-2}
  \]
  khi \(m+\alpha > 1\) và \(n-m+\beta > 1\)
- Nếu mode không nằm duy nhất trong \((0,1)\): ném `ValueError`

---

## 6. Tiêu chí nghiệm thu

| Chức năng | Tiêu chí |
|-----------|----------|
| Đặc trưng mẫu | Khớp tính tay trên mẫu nhỏ; `ddof=0` vs `ddof=1` đúng |
| KTC trung bình | Khoảng chứa trung bình mẫu; độ rộng > 0 |
| KTC tỷ lệ | Chứa \(\hat{p}\); nằm trong [0,1] |
| KTC phương sai | Chứa \(S^2\) (ddof=1); cận dưới > 0 |
| OLS | Khôi phục đúng đường thẳng đã biết; khớp tính tay |
| MLE Bernoulli | \(\hat{p} = m/n\) |
| MLE Gaussian | \(\hat{\sigma}^2\) chia n |
| MAP | Đúng công thức mode; báo lỗi khi mode biên |
| Đầu vào xấu | `ValueError` / `TypeError` rõ ràng |

---

## 7. Cách chạy

```bash
# Từ thư mục gốc package (chứa thư mục chapters/)
pip install -r requirements.txt
python -m chapters.ch6_estimation.main
pytest -q chapters/ch6_estimation/test
```

