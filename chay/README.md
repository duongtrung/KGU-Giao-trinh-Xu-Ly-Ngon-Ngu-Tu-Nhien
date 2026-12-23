# Chạy và kiểm tra bài thực hành

[Trang chính](../README.md) · [Cài đặt](../CAI-DAT.md) · [Danh sách bài](../TRA-TEN-TEP.md)

Chạy tại thư mục gốc của kho bằng Python của môi trường thực hành. Trên PowerShell, dùng `.\.venv\Scripts\python.exe` thay cho `python` nếu chưa kích hoạt môi trường.

| Lệnh | Tác dụng |
|---|---|
| `python chay/kiem_tra.py` | Kiểm tra bản v3, thư viện, mã Python, 24 tệp CSV, mã nối giữa sáu cặp tệp và dữ liệu nhúng của VN. |
| `python chay/chay.py TH01 TH04` | Chạy hai bài theo thứ tự để dùng lại kết quả về thư viện. |
| `python chay/chay.py VN KT` | Chạy hai notebook bổ sung. |
| `python chay/chay.py` | Chạy sáu chương, VN và KT. |
| `python chay/chay.py TH06 --dich "bai thu"` | Tạo thư mục kết quả mới bên trong thư mục đã chỉ định. |

Mỗi lần gọi [chay.py](chay.py) tạo một thư mục `lan-…` mới trong `ket-qua` hoặc trong thư mục đích. Mỗi notebook chạy trong một tiến trình riêng. Các bài trong cùng lần chạy có thể trao đổi tệp qua thư mục đó. Mỗi nhật ký ghi mã bài và vị trí ô tính từ đầu notebook, kể cả ô văn bản. Tệp hình có tên ghép từ mã bài, vị trí ô và số hình trong ô. TH06 còn ghi bảng kết quả, mẫu báo cáo và gói mô hình của bài.

Lệnh chạy thực thi tuần tự mã Python trong các ô của bản phát hành. Dùng Jupyter khi cần xem định dạng tương tác, kết quả biểu thức cuối ô hoặc khi đã thêm lệnh riêng của Jupyter. Chương trình không chấm phần tự luận, không tự điền phần TODO và không khởi động các giao diện tùy chọn. Hãy giữ các lựa chọn ngoại tuyến ở giá trị ban đầu khi chạy cả bộ. Chỉ thực thi notebook từ nguồn bạn tin cậy.

Tệp `tong-hop.json` ghi phiên bản giáo trình, phiên bản Python, số ô đã bắt đầu chạy, tên nhật ký và mã thoát của từng bài. Mã 0 cho biết bài đã chạy xong. Không chạy Python với `-O`, vì tùy chọn này bỏ các lệnh kiểm tra `assert`.

Nếu một bài gặp lỗi, chương trình báo vị trí nhật ký, tiếp tục các bài còn lại và trả mã thoát khác 0 khi kết thúc. Mở nhật ký để xác định ô bị lỗi trước khi thay đổi dữ liệu. Có thể chạy lại riêng bài đó, sau đó đối chiếu với [kết quả mẫu](../DOI-CHIEU-GIAO-TRINH.md).

## Kiểm tra phần tùy chọn

Cài thư viện theo [mục 4](../CAI-DAT.md). Chạy tại thư mục gốc. Các lệnh dưới đây tạo tệp tạm trong khi kiểm tra, sau đó tự dọn. Mô hình đã tải được giữ trong bộ nhớ đệm của Hugging Face.

| Lệnh | Nội dung |
|---|---|
| `python chay/kiem_tra_mo_hinh.py TH01 TH02` | Dùng underthesea để tách từ và so sánh kết quả. |
| `python chay/kiem_tra_mo_hinh.py TH04` | Đọc ba tập UIT-VSFC, kiểm tra lược đồ rồi chạy các bộ phân lớp. |
| `python chay/kiem_tra_mo_hinh.py TH05 TH06 --mau` | Dùng mô hình tiền huấn luyện trên dữ liệu tự soạn. Cờ `--mau` chỉ có tác dụng với TH05 và TH06. |
| `python chay/kiem_tra_mo_hinh.py` | Chạy lần lượt TH01, TH02, TH04, TH05 và TH06, dùng UIT-VSFC ở ba bài cuối. TH03, VN và KT đã có trong bộ chạy mặc định. |
| `python chay/kiem_tra_gradio.py` | Kiểm tra ba máy chủ cục bộ với LSA. |
| `python chay/kiem_tra_gradio.py --minilm --giu-mo` | Dùng MiniLM, kiểm tra ba máy chủ rồi giữ giao diện mở để thử trực tiếp. |

[Chương trình kiểm tra mô hình](kiem_tra_mo_hinh.py) điều chỉnh các cờ trên bản sao trong bộ nhớ, chạy từng ô và đối chiếu tên nguồn, mô hình cùng kích thước đầu ra. Dòng cuối mỗi bài báo kết quả. Mã thoát khác 0 cho biết có bài chưa đạt. Điểm phân lớp thấp hoặc sinh sai JSON vẫn là kết quả thí nghiệm cần phân tích. Mở notebook khi muốn xem từng dự đoán.

[Chương trình kiểm tra Gradio](kiem_tra_gradio.py) chạy TH06 từ đầu bằng 125 phản hồi tự soạn, kiểm tra 15 yêu cầu qua HTTP và một trường hợp gọi hàm trực tiếp. Để tự thử bằng trình duyệt, xem [ba ví dụ](../KIEM-THU.md). Trước khi đưa mã đã chỉnh sửa lên GitHub, hãy trả các biến trong notebook về giá trị mặc định và xóa đầu ra chứa dữ liệu riêng.
