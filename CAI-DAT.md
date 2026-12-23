# Cài đặt môi trường thực hành · QĐ152 v3

[Trang chính](README.md) · [Các bài theo tên tệp](TRA-TEN-TEP.md) · [Chạy tự động](chay/README.md)

Bản đối chiếu dùng CPython 3.12 trên CPU. Cần kết nối mạng để cài các gói lần đầu. Phần mặc định của tám notebook chạy được với dữ liệu đi kèm. Nếu đã có môi trường Python dùng cho môn khác, hãy tạo môi trường riêng để giữ nguyên các phiên bản ở đó.

**Chọn cách làm bài**. Nếu chỉ muốn chạy theo lô, dùng [requirements-notebook.txt](requirements-notebook.txt). Để sửa mã, vẽ hình và xem bảng ngay trong JupyterLab, dùng [requirements.txt](requirements.txt) ngay ở lệnh cài thư viện. Tệp này cài cả bộ chạy theo lô. Nếu chỉ mở một notebook trên Colab, xem mục 3.

## 1. Chuẩn bị thư mục

Nếu lấy học liệu từ GitHub, chọn **Code → Download ZIP**. Giải nén trước khi chạy. Mở PowerShell hoặc Terminal tại thư mục nhìn thấy cả `requirements-notebook.txt`, `du-lieu` và `chay`. Nếu chưa có Python 3.12, xem [trang tải Python](https://www.python.org/downloads/). Chọn đúng nhóm lệnh cho hệ điều hành.

### Windows với PowerShell

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
.\.venv\Scripts\python.exe chay\kiem_tra.py
.\.venv\Scripts\python.exe chay\chay.py TH01 TH03 VN
```

Để mở và sửa notebook, cài thêm JupyterLab rồi khởi động từ chính môi trường đó.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

Các lệnh trên gọi trực tiếp trình thông dịch của môi trường. Nếu các hướng dẫn khác trong kho dùng `python`, thay bằng `.\.venv\Scripts\python.exe` trong cửa sổ này. Không cần thay đổi chính sách thực thi PowerShell.

### macOS và Linux

```bash
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-notebook.txt
python chay/kiem_tra.py
python chay/chay.py TH01 TH03 VN
```

Nếu dùng JupyterLab, chạy tiếp hai lệnh sau. Khi mở Terminal mới, trở về thư mục học phần và chạy lại `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab
```

## 2. Kiểm tra lần chạy đầu

Trong cửa sổ lệnh, tìm dòng báo hoàn tất TH01, TH03 và VN. Đối chiếu ba bình luận “???”, “xyzabc987” và “Hàng đẹp, giao nhanh!” trong `TH01.txt` với mục 1.3.6. Mở thư mục được in ở đầu lần chạy.

1. Mở tệp `TH03.txt` và thư mục `hinh`. Đối chiếu xác suất của năm lá trên cây bigram với hình ở [trang chính](README.md).
2. Mở `VN.txt`, tìm dòng Q1. Với dữ liệu kèm theo, ba cách tra cứu lần lượt chọn A, F và B. Đọc [các thông báo](du-lieu/ung-dung/thong-bao.csv) và giải thích vì sao chỉ B đúng cả năm lẫn thủ tục.
3. Trong JupyterLab, mở notebook muốn học, chọn hạt nhân Python của môi trường vừa cài rồi dùng **Run → Run All Cells**. Khi thay đổi cách chia dữ liệu hoặc cấu hình, khởi động lại hạt nhân và chạy từ đầu. Lưu bản làm bài riêng.

## 3. Dùng Google Colab

Mở [Colab](https://colab.research.google.com/), chọn **File → Upload notebook** rồi chọn một tệp `.ipynb` đã tải. Giữ các lựa chọn mặc định và chọn **Runtime → Run all**. Nếu không có thư mục dữ liệu, notebook dùng dữ liệu nhúng. Nếu muốn sửa CSV, tải thư mục học liệu lên phiên làm việc, kiểm tra đường dẫn và chọn đúng thư mục gốc. Chẳng hạn, sau khi đã giải nén vào thư mục tên `/content/hoc-phan`, chạy ô sau trước khi đọc dữ liệu.

```python
import os
from pathlib import Path
goc = Path("/content/hoc-phan")
assert (goc / "du-lieu").is_dir()
os.environ["KGU_NLP_ROOT"] = str(goc)
```

Đối chiếu dòng thông báo nguồn dữ liệu ở ô đọc tệp. Dùng **File → Download → Download .ipynb** để giữ bài làm khi đóng phiên. Các tệp CSV, hình và mô hình sinh ra trong phiên cần được lưu riêng nếu muốn dùng lại.

Nếu chạy một tệp rời, dữ liệu nhúng được dùng khi notebook không tìm thấy thư mục dữ liệu. Riêng bài KT luôn dùng các số liệu đã chép từ ví dụ để làm mốc đối chứng. Nếu có sẵn thư mục dữ liệu, hãy giữ đủ các tệp trong chương. Một tệp thiếu trong thư mục đã tìm thấy có thể làm dừng bài.

## 4. Phần mở rộng tùy chọn

Thực hiện trong môi trường Python 3.12 của mục 1. Trên PowerShell, dùng `.\.venv\Scripts\python.exe` thay cho `python` nếu chưa kích hoạt môi trường. Lệnh `-m pip` luôn dùng trình cài đặt của đúng Python vừa gọi. Khởi động lại nhân Jupyter sau khi cài.

### Mở ba giao diện với dữ liệu tự soạn

Chọn [bộ gói Gradio](requirements-gradio.txt) nếu chỉ cần minh họa TH06. Các giao diện có thể hoạt động với TF-IDF và LSA ngay cả khi chưa cài PyTorch.

```bash
python -m pip install -r requirements-gradio.txt
python -m pip check
python chay/kiem_tra_gradio.py --giu-mo
```

Đợi dòng báo ba giao diện đã vượt qua kiểm tra. Mở từng địa chỉ `http://127.0.0.1:…` được in ra, sau đó nhấn Enter tại cửa sổ lệnh để đóng cả ba. Bỏ `--giu-mo` nếu chỉ muốn chạy bộ kiểm tra. Trong notebook, có thể mở từng giao diện ngay ở cuối phần tương ứng. Máy đang chạy Python cũng là máy dùng để mở địa chỉ này. Không cần đường dẫn chia sẻ công khai.

### Cài trọn bộ mô hình, dữ liệu và giao diện

Dùng [bộ gói tùy chọn](requirements-tuy-chon.txt) thay cho bộ gói Gradio ở trên nếu cần các mô hình. Bộ này đã bao gồm Gradio. Để dùng CPU với Linux x86-64 hoặc Windows x64, cài PyTorch trước bằng lệnh dưới đây. Trên macOS với Apple Silicon, thay lệnh này bằng `python -m pip install torch==2.8.0`.

```bash
python -m pip install torch==2.8.0+cpu --extra-index-url https://download.pytorch.org/whl/cpu
```

Sau đó chạy các lệnh sau. Nếu dùng giao diện JupyterLab, cài thêm [requirements.txt](requirements.txt) như ở mục 1.

```bash
python -m pip install -r requirements-tuy-chon.txt
python -m pip check
python chay/kiem_tra_mo_hinh.py TH01 TH02
python chay/kiem_tra_gradio.py --minilm
```

Lần đầu dùng một mô hình, phần mềm tải các tệp từ Hugging Face và lưu vào bộ nhớ đệm. Riêng ba tệp trọng số có tổng dung lượng khoảng **2,57 GB**, chưa tính thư viện và bộ tách token. Có thể bắt đầu với MiniLM (khoảng 471 MB). Phép suy luận thực hiện trên máy chạy Python. Trên CPU, xử lý cả tập UIT-VSFC và sinh nhiều câu trả lời với Qwen có thể mất vài phút mỗi bài. Trong cả hai cách cài, dữ liệu và trọng số bên ngoài không nằm trong tệp ZIP.

### Chọn cấu hình trong notebook

| Mục đích | Đặt trong notebook | Dấu hiệu cần kiểm tra |
|---|---|---|
| Tách từ ở TH01 và TH02 | Phần 0, `DUNG_UNDERTHESEA = True` | TH01 in ba ví dụ. TH02 đối chiếu năm câu và thứ hạng trên 12 truy vấn. |
| Dùng UIT-VSFC ở TH04 | Phần 2, `DUNG_DU_LIEU_MAU = False` | Nguồn là UIT-VSFC. Kiểm tra ba tập trước khi học. |
| Dùng UIT-VSFC ở TH05 và TH06 | Phần 0, `DUNG_UIT_VSFC = True` | Tùy chọn độc lập với mô hình. TH05 lấy mẫu con. TH06 giữ cách chia do tác giả công bố. |
| Bật cả ba mô hình ở TH05 | Phần 0, `TRUC_TUYEN = True` | MiniLM mã hóa câu, XLM-R điền token bị che, Qwen sinh phản hồi. |
| Chỉ thử một mô hình ở TH05 | Giữ `TRUC_TUYEN = False`. Thay vế phải của một trong ba biến `DUNG_MINILM`, `CHAY_MLM`, `DUNG_QWEN` bằng `True`. | Chẳng hạn, đặt `CHAY_MLM = True` để chỉ tải XLM-R. |
| Dùng MiniLM ở TH06 | Phần 0, `TRUC_TUYEN = True` | Kiểm tra số chiều 384. Việc chọn bộ phân lớp phụ thuộc macro-F1 trên tập xác thực. |
| Mở Gradio ở TH06 | Sau khi chạy phần tương ứng, bật riêng `CHAY_DEMO_A`, `CHAY_DEMO_B` hoặc `CHAY_DEMO_C`. | Chạy lại ô với cờ bằng `False` để đóng giao diện đó. |

Sau khi đổi dữ liệu hoặc mô hình, khởi động lại nhân rồi chạy từ đầu. Một lỗi tải sẽ dừng bài để người học biết cấu hình nào chưa hoạt động. Muốn trở lại chế độ ngoại tuyến, đặt các cờ về giá trị ban đầu. Phần 2 của TH04 dùng `DUNG_DU_LIEU_MAU = True`. Tham khảo [kết quả và phạm vi kiểm thử](KIEM-THU.md) trước khi so sánh điểm.

## 5. Kiểm tra cả bộ trước buổi học

Từ thư mục gốc đã giải nén, dùng `python chay/chay.py` trên macOS và Linux trong môi trường vừa kích hoạt. Trên PowerShell, dùng `.\.venv\Scripts\python.exe chay\chay.py`. Kiểm tra dòng “Số bài hoàn tất 8 / 8” và xem từng mã thoát trong `tong-hop.json`. Khi thử một thay đổi, chạy lại riêng bài đó, chẳng hạn `python chay/chay.py TH04`. Mỗi lần chạy tạo một thư mục riêng để dễ so sánh.

## 6. Nếu gặp lỗi

| Dấu hiệu | Cách kiểm tra |
|---|---|
| Không thấy tệp yêu cầu | Mở đúng thư mục đã giải nén. Nếu thấy thêm một thư mục cùng tên, mở tiếp một cấp. |
| Đã cài gói nhưng vẫn báo thiếu | In `import sys; print(sys.executable)` trong notebook. So sánh với đường dẫn Python vừa dùng để cài gói. |
| Sửa CSV nhưng kết quả giữ nguyên | Kiểm tra biến `KGU_NLP_ROOT`, thông báo về nguồn CSV và bản nhúng. Khởi động lại hạt nhân rồi chạy lại. |
| Một tiếng Việt bị tách thành nhiều mảnh | Kiểm tra mã hóa UTF-8. Ba văn bản NFD ở TH02 được giữ có chủ đích. So sánh trước và sau NFC ngay trong bài. |
| Điểm khác số in trong sách | Đối chiếu dữ liệu, tập chia, cách tách từ, quy tắc làm tròn và tên mô hình trong [bảng đối chiếu](DOI-CHIEU-GIAO-TRINH.md). |
| Đang chạy tự động thì một bài dừng | Mở tệp nhật ký của bài trong thư mục kết quả. Dòng bắt đầu bằng mã bài và số ô chỉ vị trí cần kiểm tra. |
| Không tải được dữ liệu hoặc mô hình | Kiểm tra kết nối đến Hugging Face, dung lượng đĩa và tên phiên bản. Tắt các biến môi trường `HF_HUB_OFFLINE` và `TRANSFORMERS_OFFLINE` nếu định tải lần đầu. Nếu kết nối bị ngắt, ô nạp mô hình sẽ thử lại. Nếu vẫn dừng, chạy lại ô đó sau khi mạng ổn định. Các tệp đã tải đủ vẫn được giữ trong bộ nhớ đệm. |
| Địa chỉ Gradio không mở | Xem địa chỉ được in ở lần chạy hiện tại. Giữ cửa sổ lệnh đang chạy và mở trên cùng máy. Nếu dùng proxy, thêm `127.0.0.1,localhost` vào danh sách `NO_PROXY` của môi trường. |
| Máy thiếu bộ nhớ | Đóng nhân Python cũ rồi chỉ bật một mô hình ở TH05. Thử `--mau` với TH05 hoặc TH06 trước khi chạy UIT-VSFC. |
