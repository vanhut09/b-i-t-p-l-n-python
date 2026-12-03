# PROMPT_LOG.md – Nhật ký sử dụng AI

**Phần công việc:** Chapter 6 (Đặc trưng mẫu & ước lượng) + soạn `prompt_templates` / `checklist` (theo phân công nhóm)

> Điền tên của bạn vào các chỗ `[Họ tên]` trước khi nộp / commit.

---

## Lần 1: Phân tích tài liệu và yêu cầu Chapter 6

- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** [Họ tên]
- **Chapter / phần công việc:** Chapter 6 – Đặc trưng mẫu, khoảng tin cậy, OLS, MLE, MAP
- **Mục tiêu sử dụng prompt:**
  - Đọc PDF phần đặc trưng mẫu & phương pháp ước lượng
  - Xác định công thức, ký hiệu, điều kiện áp dụng
  - Lập danh sách chức năng cần code trước khi viết
- **Prompt đã sử dụng:**
  - Prompt 01 – Đọc và phân tích tài liệu chapter
  - Prompt 02 – Phân tích yêu cầu trước khi lập trình
- **File được tạo / thay đổi:**
  - `prompt_log.md` (file này)
  - Ghi chú nội bộ để soạn `spec.md`
- **Kết quả AI đề xuất (đã lọc):**
  - Nhóm chức năng: đặc trưng mẫu (mean, variance n / n−1, std, frequency); KTC (mean–t, tỷ lệ–Wald, phương sai–χ²); OLS một biến; MLE Bernoulli & Gaussian; MAP Bernoulli + Beta
  - Phân biệt công thức chia n (MLE / giáo trình) và chia n−1 (ước lượng không chệch)
  - Cảnh báo: KTC tỷ lệ Wald chỉ phù hợp mẫu lớn
- **Phần thành viên đã kiểm tra và chỉnh sửa:**
  - Đối chiếu lại công thức với PDF (trung bình, phương sai, OLS, MLE, MAP)
  - Không đưa vào phạm vi các mục ngoài phân công
- **Trạng thái:** đã xác minh

---

## Lần 2: Soạn prompt templates và checklist

- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** [Họ tên]
- **Chapter / phần công việc:** Flow – `prompt_templates.md`, `checklist.md`
- **Mục tiêu sử dụng prompt:**
  - Chuẩn hóa bộ prompt dùng chung cho nhóm (đọc PDF, viết code, test, specs, analyst, ghi log, pre-commit)
  - Checklist theo dõi hoàn thành phần prompt và Chapter 6
- **Prompt đã sử dụng / mô tả ngắn:**
  - Tự soạn + rà soát theo yêu cầu phân công (2 người soạn prompt + checklist)
  - Tham chiếu Prompt 08 (khung ghi `PROMPT_LOG`)
- **File được tạo / thay đổi:**
  - `flow/prompt_templates.md` (bản chuẩn trong repo)
  - `flow/checklist.md`
- **Kết quả AI đề xuất:**
  - 9 prompt: phân tích tài liệu → phân tích yêu cầu → viết code → test → review → specs → analyst → prompt log → pre-commit
  - Quy tắc chống bịa công thức / log / kết quả test
  - Checklist tách phần A (prompt) / B (Chapter 6) / C (trước khi nộp) / D (bảng tiến độ)
- **Phần thành viên đã kiểm tra và chỉnh sửa:**
  - Rà nội dung prompt cho khớp `RULES.md` và cấu trúc repo
  - Ghi nhận cần sửa Prompt 03 thành generic (Chapter [SỐ], không gắn cứng Ch6) – sẽ cập nhật khi merge
- **Trạng thái:** đã xác minh (nội dung chính); còn việc nhỏ generic Prompt 03

---

## Lần 3: Viết code Chapter 6 và kiểm thử

- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** [Họ tên]
- **Chapter / phần công việc:** Chapter 6 – triển khai code + pytest
- **Mục tiêu sử dụng prompt:**
  - Hỗ trợ triển khai hàm theo công thức giáo trình
  - Viết test đối chiếu tính tay, không dùng chính hàm đang test làm đáp án chuẩn
- **Prompt đã sử dụng:**
  - Prompt 03 – Hỗ trợ viết code chapter
  - Prompt 04 – Tạo bộ kiểm thử Pytest
  - Prompt 05 – Rà soát code (sau khi có bản nháp)
- **File được tạo / thay đổi:**
  - `chapter6.py` – toàn bộ hàm + `main()` demo
  - `test_chapter6.py` – 13 test (tách riêng)
- **Kết quả AI đề xuất (đã chỉnh):**
  - OLS dùng công thức đóng (phương trình chuẩn), không phụ thuộc `np.linalg.lstsq`
  - Mean / variance / Gaussian MLE tính tường minh từ tổng
  - MAP Beta: mode \((m+\alpha-1)/(n+\alpha+\beta-2)\); báo lỗi khi mode không nằm duy nhất trong (0,1)
  - KTC: dùng `scipy.stats` chỉ để lấy quantile t / χ² / N(0,1)
- **Phần thành viên đã kiểm tra và chỉnh sửa:**
  - Chạy demo: `python chapter6.py`
  - Chạy test: `pytest -q test_chapter6.py` → **13 passed**
  - Đối chiếu tay: mean 5.4; OLS a=1.5, b=0.8; MLE p̂=0.6; MAP 4/7; σ̂²=2/3
  - Tách test ra file riêng theo yêu cầu nhóm
- **Trạng thái:** đã xác minh

---

## Lần 4: Specs, analyst và hoàn thiện bàn giao

- **Ngày thực hiện:** 03/12/2026
- **Người thực hiện:** [Họ tên]
- **Chapter / phần công việc:** Chapter 6 – `spec.md` / `specs.md`, `analyst.md`, đóng gói
- **Mục tiêu sử dụng prompt:**
  - Viết đặc tả khớp code thật
  - Ghi báo cáo chạy thật (không bịa log)
- **Prompt đã sử dụng:**
  - Prompt 06 – Viết specs
  - Prompt 07 – Viết analyst sau khi chạy chương trình
  - Prompt 08 – Cập nhật PROMPT_LOG (mục này)
- **File được tạo / thay đổi:**
  - `specs.md` (phạm vi, công thức, input/output, tiêu chí nghiệm thu)
  - `analyst.md` (môi trường, lệnh, kết quả demo, 13 passed, hạn chế)
  - `prompt_log.md` (file này)
  - `chapter6_code.zip` / bản `chapter6.py` + `test_chapter6.py` để merge vào `chapters/ch6_estimation/`
- **Kết quả AI đề xuất:**
  - Sửa mâu thuẫn bản specs cũ (trước ghi MLE/MAP “chưa làm” nhưng code đã có)
  - Analyst ghi rõ Python/NumPy/SciPy/Pytest và log chạy thật
- **Phần thành viên đã kiểm tra và chỉnh sửa:**
  - Specs đồng bộ với code hiện tại
  - Analyst không để placeholder môi trường
  - Ghi nhận việc còn lại khi merge vào monorepo: thống nhất tên folder `ch6_estimation`, ngoại lệ SciPy trong `RULES.md` cho quantile
- **Trạng thái:** đã xác minh (code + test + specs + analyst bản standalone); **chờ merge** vào repo chính

---

## Tóm tắt file bàn giao (phần đã làm)

| File | Mô tả |
|------|--------|
| `chapter6.py` | Code Chapter 6 + demo |
| `test_chapter6.py` | 13 test pytest |
| `specs.md` / nội dung specs trong package | Đặc tả chức năng |
| `analyst.md` | Báo cáo chạy thật |
| `prompt_log.md` | Nhật ký AI (file này) |
| `flow/prompt_templates.md`, `flow/checklist.md` | Bộ prompt + checklist (bản nhóm) |

## Việc còn lại liên quan phần này

1. Merge `chapter6.py` + `test_chapter6.py` + specs + analyst vào `chapters/ch6_estimation/`.
2. Sửa Prompt 03 thành generic (`Chapter [SỐ]`).
3. Cập nhật bảng tiến độ trong `checklist.md`.
4. Thống nhất với nhóm: ngoại lệ `scipy.stats` (ppf) cho Chapter 6 trong `RULES.md`.

---

**Quy ước trạng thái:** `đã xác minh` / `cần kiểm tra` / `không sử dụng` / `chờ merge`

