# Nhật ký sử dụng AI – Chương 3: Giải tích ma trận

## 1. Tài liệu tham khảo

Tài liệu được sử dụng làm cơ sở triển khai: *Math for Machine Learning*, tệp PDF do người học cung cấp, Chương 3 – các mục 3.1 đến 3.7.

## 2. Yêu cầu chính

“Xây dựng chương trình Python cho Chương 3 – Giải tích ma trận. Chương trình cần hỗ trợ đạo hàm cấp cao, khai triển Taylor và Maclaurin, đạo hàm riêng, gradient, Hessian, tìm và phân loại điểm dừng, Jacobian, quy tắc tích, quy tắc chuỗi, các công thức đạo hàm véc-tơ/ma trận thường gặp và kiểm tra gradient bằng phương pháp số. Sử dụng SymPy cho phép tính ký hiệu, NumPy cho phép tính số; đồng thời tạo bộ kiểm thử, đặc tả, README và tệp yêu cầu thư viện. Trình bày tài liệu và chú thích bằng tiếng Việt.”

## 3. Quyết định triển khai

- Dùng SymPy để tính đạo hàm ký hiệu, gradient, Hessian, Jacobian và đa thức Taylor.
- Dùng NumPy để thực hiện các phép tính véc-tơ, ma trận, trị riêng Hessian và sai phân hữu hạn.
- Ma trận đạo hàm của hàm véc-tơ được viết theo quy ước của tài liệu môn học (biến × thành phần đầu ra), tức là chuyển vị so với quy ước Jacobian mặc định của SymPy.
- Dùng sai phân trung tâm để xấp xỉ đạo hàm số.
- Phân loại điểm dừng hai biến bằng \(\Delta=f_{xx}f_{yy}-f_{xy}^2\); với số chiều tổng quát, sử dụng dấu các trị riêng của Hessian.
- Trường hợp suy biến hoặc không đủ điều kiện kết luận được trả về trạng thái không kết luận.
- Kiểm tra kích thước dữ liệu và các tham số đầu vào trước khi tính toán.

## 4. Kiểm thử

Chạy lệnh:

```bash
python -m unittest -v testcase.py
```

Bộ kiểm thử kiểm tra các nhóm chức năng: đạo hàm cấp cao, Taylor/Maclaurin, Taylor nhiều biến theo hướng, đạo hàm riêng, gradient, Hessian, Jacobian, phân loại điểm dừng, quy tắc tích, quy tắc chuỗi, công thức đạo hàm ma trận và kiểm tra gradient bằng sai phân trung tâm.

## 5. Ghi chú

Tên hàm Python được giữ bằng tiếng Anh để dễ sử dụng trong mã nguồn và tương thích với các thư viện lập trình; tài liệu, chú thích và thông báo trong chương trình được Việt hóa.
