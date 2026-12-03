# PROMPT_LOG.md -- NHẬT KÝ SỬ DỤNG AI

## Lần 1: Đọc, phân tích tài liệu và yêu cầu lập trình Chapter 3

-   **Ngày thực hiện:** \[ĐIỀN NGÀY THỰC HIỆN\]
-   **Người thực hiện:** \[ĐIỀN HỌ TÊN\]
-   **Chapter/phần công việc:** Chapter 3 -- Giải tích ma trận (Matrix
    Calculus)
-   **Mục tiêu sử dụng prompt:**
    -   Đọc và xác định cấu trúc nội dung Chapter 3 trong tài liệu
        `Math_for_ML_chapter3,4.pdf`.
    -   Tóm tắt các khái niệm, định nghĩa, ký hiệu và công thức thuộc
        phần giải tích ma trận.
    -   Phân tích yêu cầu trước khi lập trình: xác định chức năng, dữ
        liệu đầu vào, kết quả đầu ra, trường hợp biên và các trường hợp
        cần kiểm thử.
-   **Prompt đã sử dụng / mô tả ngắn:** Yêu cầu AI đọc tài liệu Chapter
    3, hệ thống hóa nội dung theo từng mục và đề xuất phạm vi chức năng
    Python có thể triển khai dựa trên các công thức trong tài liệu.
-   **File được tạo/thay đổi:** `spec.md` và các file mã nguồn dự kiến
    trong thư mục `ch3_matrix`.
-   **Kết quả AI đề xuất:**
    -   Xác định các nội dung chính gồm: xấp xỉ hàm một biến bằng khai
        triển Taylor; hàm nhiều biến và đạo hàm riêng; điều kiện cực trị
        của hàm nhiều biến; gradient và Hessian của hàm vô hướng; đạo
        hàm của hàm có biến đầu vào là ma trận; đạo hàm của hàm có đầu
        ra là véc tơ.
    -   Đề xuất chia chương trình thành các nhóm chức năng độc lập để
        thuận tiện cài đặt và kiểm thử.
    -   Đề xuất kiểm tra đầu vào như số chiều véc tơ/ma trận, kích thước
        không tương thích, dữ liệu không hợp lệ và sai số số học.
-   **Phần thành viên đã kiểm tra và chỉnh sửa:** \[GHI RÕ NỘI DUNG ĐÃ
    ĐỐI CHIẾU VỚI TÀI LIỆU VÀ ĐÃ SỬA\]
-   **Trạng thái:** cần kiểm tra

------------------------------------------------------------------------

## Lần 2: Xác định phạm vi công thức và chức năng cần lập trình trong Chapter 3

-   **Ngày thực hiện:** \[ĐIỀN NGÀY THỰC HIỆN\]
-   **Người thực hiện:** \[ĐIỀN HỌ TÊN\]
-   **Chapter/phần công việc:** Chapter 3 -- Phạm vi công thức và chức
    năng triển khai bằng Python
-   **Mục tiêu sử dụng prompt:** Chuyển các nội dung toán học trong
    Chapter 3 thành danh sách chức năng có thể lập trình, đồng thời xác
    định dữ liệu đầu vào, kết quả đầu ra và cách kiểm thử cho từng chức
    năng.
-   **Prompt đã sử dụng / mô tả ngắn:** Yêu cầu AI liệt kê các nhóm công
    thức trong Chapter 3 có thể triển khai bằng Python; với mỗi nhóm,
    nêu ý nghĩa, đầu vào, đầu ra và trường hợp kiểm thử tương ứng.
-   **File được tạo/thay đổi:** `spec.md`, `chapter3.py`, `testcase.py`
    \[ĐIỀU CHỈNH THEO FILE THỰC TẾ\].
-   **Kết quả AI đề xuất:**
    -   Nhóm xấp xỉ hàm một biến: tính đạo hàm cấp cao đối với các hàm
        phù hợp và xấp xỉ giá trị hàm bằng đa thức Taylor/Maclaurin.
    -   Nhóm hàm nhiều biến: tính đạo hàm riêng cấp một, đạo hàm riêng
        cấp hai và đạo hàm hỗn hợp.
    -   Nhóm cực trị: xác định điểm dừng thông qua gradient; xây dựng ma
        trận Hessian và hỗ trợ kiểm tra điều kiện cực trị trong những
        trường hợp phù hợp.
    -   Nhóm đạo hàm ma trận: tính gradient của hàm vô hướng theo véc tơ
        hoặc ma trận đầu vào.
    -   Nhóm hàm đầu ra véc tơ: biểu diễn và tính ma trận đạo
        hàm/Jacobian theo quy ước được sử dụng trong tài liệu.
    -   Xây dựng các trường hợp kiểm thử cho kết quả thông thường, đầu
        vào biên, sai kích thước và trường hợp không thể kết luận chỉ từ
        điều kiện cần/đủ đang xét.
-   **Phần thành viên đã kiểm tra và chỉnh sửa:** \[GHI RÕ CÔNG THỨC,
    CHỨC NĂNG VÀ PHẠM VI ĐÃ XÁC NHẬN\]
-   **Trạng thái:** cần kiểm tra

------------------------------------------------------------------------

## Lần 3: Rà soát mã nguồn và kiểm thử các chức năng Chapter 3

-   **Ngày thực hiện:** \[ĐIỀN NGÀY THỰC HIỆN\]
-   **Người thực hiện:** \[ĐIỀN HỌ TÊN\]
-   **Chapter/phần công việc:** Chapter 3 -- Rà soát tính đúng đắn của
    các hàm giải tích ma trận
-   **Mục tiêu sử dụng prompt:** Kiểm tra sự phù hợp giữa mã nguồn
    Python, công thức toán học trong tài liệu và kết quả của các bộ kiểm
    thử; phát hiện lỗi xử lý dữ liệu và trường hợp biên.
-   **Prompt đã sử dụng / mô tả ngắn:** Yêu cầu AI rà soát từng hàm
    trong `chapter3.py`, đối chiếu với công thức tương ứng trong Chapter
    3, kiểm tra tính nhất quán về kích thước véc tơ/ma trận và đề xuất
    kiểm thử bổ sung.
-   **File được tạo/thay đổi:** `chapter3.py`, `testcase.py`,
    `README.md` \[ĐIỀU CHỈNH THEO FILE THỰC TẾ\].
-   **Kết quả AI đề xuất:**
    -   Kiểm tra đạo hàm riêng, gradient, Hessian và Jacobian bằng các
        hàm có kết quả giải tích đã biết.
    -   Đối chiếu kết quả xấp xỉ Taylor với giá trị hàm tại các điểm
        thử; lưu ý sai số phụ thuộc vào điểm khai triển và bậc khai
        triển.
    -   Kiểm tra Hessian và Jacobian có kích thước phù hợp với số biến
        đầu vào và số thành phần đầu ra.
    -   Bổ sung kiểm tra dữ liệu đầu vào rỗng, sai kiểu, sai số chiều và
        tham số không hợp lệ.
    -   Phân biệt rõ điểm dừng với điểm cực trị; không kết luận cực đại
        hoặc cực tiểu nếu điều kiện toán học chưa đủ để xác định.
    -   Ghi nhận kết quả chạy kiểm thử thực tế sau khi thành viên thực
        hiện, không tự điền số lượng kiểm thử đạt nếu chưa chạy chương
        trình.
-   **Phần thành viên đã kiểm tra và chỉnh sửa:** \[GHI RÕ CÁC LỖI ĐÃ
    SỬA VÀ KẾT QUẢ KIỂM THỬ THỰC TẾ\]
-   **Trạng thái:** cần kiểm tra

------------------------------------------------------------------------

## Ghi chú

-   Nội dung nhật ký cần phản ánh đúng những prompt đã sử dụng và công
    việc thực tế của nhóm.
-   Thay các phần `[ĐIỀN ...]` và `[GHI RÕ ...]` bằng thông tin thật
    trước khi nộp.
-   Chỉ chuyển trạng thái thành **đã xác minh** sau khi đã đối chiếu
    công thức với tài liệu, chạy mã nguồn và kiểm tra kết quả.
-   Tên file, số lượng hàm và số lượng test phải khớp với phiên bản cuối
    cùng trong thư mục `ch3_matrix`.
