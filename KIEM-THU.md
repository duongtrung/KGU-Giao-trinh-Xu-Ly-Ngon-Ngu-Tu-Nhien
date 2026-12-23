# Kiểm thử mã thực hành v3.1

[Trang chính](README.md) · [Cài đặt](CAI-DAT.md) · [Các lệnh kiểm tra](chay/README.md) · [Đối chiếu giáo trình v3](DOI-CHIEU-GIAO-TRINH.md)

Bản v3.1 giữ sáu chương và hai bài bổ sung của giáo trình QĐ152 v3. Các kết quả dưới đây dùng để kiểm tra thao tác và giải thích một lần chạy cụ thể. Khi đổi dữ liệu, phần cứng hoặc cách giải mã, hãy ghi lại cấu hình và đánh giá lại.

## Chọn phép thử

| Cần kiểm tra | Lệnh chạy từ thư mục gốc | Cách nhận biết |
|---|---|---|
| Cấu trúc và dữ liệu | `python chay/kiem_tra.py` | Đọc được 8 notebook và 24 CSV, kiểm tra được các khóa liên kết. |
| Toàn bộ bài mặc định | `python chay/chay.py` | 8/8 bài, tổng cộng 287 ô Python. Nhật ký nằm trong `ket-qua`. |
| Tách từ | `python chay/kiem_tra_mo_hinh.py TH01 TH02` | Báo tên underthesea, đối chiếu 3 câu ở TH01 và 5 câu ở TH02. |
| Dữ liệu UIT-VSFC | `python chay/kiem_tra_mo_hinh.py TH04` | Đọc đủ tập huấn luyện, xác thực và kiểm tra. |
| Mô hình trên 125 phản hồi | `python chay/kiem_tra_mo_hinh.py TH05 TH06 --mau` | TH05 dùng ba mô hình. TH06 tạo ma trận huấn luyện 75 × 384. |
| Mô hình với UIT-VSFC | `python chay/kiem_tra_mo_hinh.py TH05 TH06` | TH05 đánh giá hai prompt trên cùng 30 câu cuối. TH06 tạo ma trận huấn luyện 11.426 × 384. |
| Ba giao diện | `python chay/kiem_tra_gradio.py --giu-mo` | Mỗi ứng dụng có một địa chỉ cục bộ riêng. Thêm `--minilm` để kiểm tra với MiniLM. |

Các bài đã được chạy trên Linux x86-64, Python 3.12.16 và CPU. Môi trường dùng PyTorch 2.8.0+cpu, Transformers 4.57.3, Sentence Transformers 5.1.2, underthesea 9.5.0, Gradio 5.49.1 và gradio-client 1.13.3. Hai cách cài gói Gradio riêng và cài trọn bộ tùy chọn đều được kiểm tra trong môi trường mới bằng `pip check`. Mã từng ô được chạy bằng Python hoặc IPython. Các thao tác giao diện được thử trên Chromium. Chưa kiểm thử GPU, Colab, Windows, macOS hoặc phiên JupyterLab tương tác.

## Ba tình huống thực hành với Gradio

Chờ chương trình in địa chỉ rồi mở từng trang. Các máy chủ chỉ lắng nghe ở `127.0.0.1`. Nút **Xóa** đưa biểu mẫu về trạng thái ban đầu. Chỉ nhập dữ liệu giả định.

| Giao diện TH06 | Thao tác | Kết quả cần đối chiếu |
|---|---|---|
| A · Cảm xúc | Nhập “Thầy dạy dễ hiểu” rồi chọn **Phân tích**. Thử lại với chữ in hoa và khoảng trắng thừa. | Hai lần trả về cùng nhãn, độ tin cậy và cờ cần người xem. Với “???”, không gán nhãn và chuyển cho người đọc. |
| B · Tra cứu | Nhập “mỗi bài thực hành được tính mấy phần trăm điểm?” rồi chọn **Tìm tài liệu**. | Trong cả hai cấu hình đã thử, F02 đứng đầu. [Mục F02](du-lieu/th06/hoi_dap.csv) nêu mỗi bài chiếm 8% điểm học phần. Đối chiếu F01 để phân biệt điểm một bài và điểm cả phần thực hành. |
| C · Gợi ý phim | Chọn hàng ví dụ “Phim rất hay” và “Hơi chán”, kiểm tra tên hai phim rồi chọn **Gợi ý phim**. | Ba phim gợi ý không trùng hai phim đã chọn. Thử chọn cùng phim ở hai dòng, sau đó bỏ trống cả hai để xem hướng dẫn nhập lại. |

Mỗi lần chạy [bộ kiểm tra giao diện](chay/kiem_tra_gradio.py) gửi **15 yêu cầu dự đoán** qua HTTP, gồm 5 cho A, 3 cho B và 7 cho C. Ngoài ra, chương trình gọi trực tiếp hàm C với tên phim ngoài danh sách. Mỗi trang phải mở được, thứ tự kết quả phải khớp với hàm trong notebook và cả ba máy chủ phải đóng sau khi kiểm tra. Thao tác nhập, bấm nút, chọn hàng ví dụ và xóa trên Chromium đã được thử riêng với LSA và MiniLM.

A dùng bộ phân lớp được chọn trên tập xác thực rồi nạp lại từ tệp. B kết hợp TF-IDF với bộ mã hóa câu. C dùng TF-IDF và điểm cảm xúc từ bình luận. Khi bật MiniLM, C vẫn thực hiện đúng bài toán gợi ý đã nêu trong giáo trình.

## Đọc kết quả khi bật mô hình

- **TH02.** Với 24 văn bản và 12 truy vấn, cấu hình C đưa tài liệu đúng lên đầu 10 lần với từ điển và 11 lần với underthesea. Kiểm tra cụm “lịch sử” trong văn bản DL4.
- **TH04.** [UIT-VSFC](https://huggingface.co/datasets/uitnlp/vietnamese_students_feedback) có 11.426 câu huấn luyện, 1.583 câu xác thực và 3.166 câu kiểm tra. Bài kiểm tra số dòng, cột và miền nhãn của từng tập khi tải.
- **TH05.** Mẫu con UIT-VSFC có 2.458/273/767 câu theo thứ tự ba tập. Bốn prompt dùng chung 12 câu xác thực. Hai prompt được chọn dùng chung 30 câu kiểm tra. Nhật ký có 4 × 12 + 2 × 30 = 108 lượt phân lớp. Thử một mô hình trên ít câu giúp giảm thời gian chạy, nhưng độ chênh vài câu đúng có thể làm thay đổi thứ hạng.
- **TH06.** Khi dùng UIT-VSFC, MiniLM mã hóa 13.009 câu huấn luyện và xác thực. Hồi quy logistic với TF-IDF đạt macro-F1 xác thực 0,7710, với MiniLM đạt 0,7172. Chương trình chọn TF-IDF rồi mới tính macro-F1 kiểm tra 0,724. Trên dữ liệu khác, hãy chọn lại theo kết quả xác thực.

Ở TH05, XLM-R trả về năm ứng viên theo xác suất giảm dần cho từng vị trí bị che. Trong câu “Sinh viên đang &lt;mask&gt; bài trong thư viện.”, từ “làm” đứng đầu với xác suất xấp xỉ 0,424. Nếu thấy thông báo hai tham số `roberta.pooler.dense` chưa dùng, hãy đối chiếu tên tác vụ. Phép điền từ dùng biểu diễn tại vị trí bị che, nên lớp gộp biểu diễn toàn câu không tham gia phép dự đoán này.

**Ví dụ đọc lỗi của Qwen.** Trong lần chạy trên CPU, cả ba câu trả lời ở Phần 6.5 đều có khung mã Markdown. Khi đọc nguyên văn như JSON, không câu nào đạt. Ô kiểm tra giữ kết quả ban đầu và chấm lại sau khi bỏ một cặp dấu bao. Sau bước này, thông báo thứ ba đúng cả ba trường. Thông báo thứ nhất vẫn sai tên học phần, còn thông báo thứ hai có trường thừa. Sinh được văn bản, đọc được JSON và trích đúng toàn bộ thông tin là ba tiêu chí riêng.

## Phiên bản và phạm vi phân phối

Mã dùng phiên bản cố định trên Hugging Face. Các liên kết dẫn đến đúng phiên bản đã dùng để kiểm tra.

| Mô hình | Phiên bản | Công việc |
|---|---|---|
| [MiniLM đa ngữ](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/e8f8c211226b894fcb81acc59f3b34ba3efd5f42) | `e8f8c211226b894fcb81acc59f3b34ba3efd5f42` | Mã hóa câu ở TH05 và TH06 |
| [XLM-R base](https://huggingface.co/FacebookAI/xlm-roberta-base/tree/e73636d4f797dec63c3081bb6ed5c7b0bb3f2089) | `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089` | Điền token ở TH05 |
| [Qwen2.5 0.5B Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) | `7ae557604adf67be50417f59c2c2f167def9a775` | Phân lớp bằng prompt, lấy mẫu và trích xuất ở TH05 |

Kho học liệu gồm dữ liệu thực hành tự soạn và bảng đối chiếu nghiên cứu. Mô hình và UIT-VSFC được tải riêng từ nguồn khi chọn. Hãy xem điều kiện sử dụng từng nguồn. Để chuẩn bị buổi học không có mạng, chạy trước các lệnh dùng mô hình với `--mau` trên chính máy sẽ dạy. Giữ bộ nhớ đệm của cùng tài khoản. Các bài đọc UIT-VSFC trực tiếp từ nguồn vẫn cần mạng. Các bài mặc định chỉ cần bộ gói cơ bản cùng dữ liệu có sẵn.
