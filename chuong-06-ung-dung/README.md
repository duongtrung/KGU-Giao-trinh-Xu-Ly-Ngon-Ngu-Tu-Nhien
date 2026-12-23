# Chương 6. Ứng dụng xử lý ngôn ngữ tự nhiên

Mở [TH06_Ung_dung_NLP.ipynb](TH06_Ung_dung_NLP.ipynb) trong Jupyter hoặc Google Colab. Chạy Phần 0 và 1, chọn Phần 2, 3 hoặc 4 theo hướng đồ án rồi chạy Phần 5 để tổng hợp. Có thể chạy cả ba hướng trong cùng một phiên. Mặc định notebook chạy ngoại tuyến, dùng dữ liệu tự soạn và LSA trên N-gram ký tự. Các giao diện Gradio đều tắt.

Sau khi [cài các gói tùy chọn](../CAI-DAT.md), đặt `TRUC_TUYEN = True` để dùng MiniLM. Biến `DUNG_UIT_VSFC` quyết định nguồn phản hồi sinh viên. Đặt biến này bằng `True` để dùng UIT-VSFC hoặc giữ `False` để thử mô hình trên 125 câu tự soạn. Sau mỗi lần đổi, chạy lại từ đầu. Đối chiếu tên bộ mã hóa và nguồn dữ liệu trước khi sử dụng kết quả.

Để chạy cả ba giao diện trên máy cá nhân, dùng `python chay/kiem_tra_gradio.py --giu-mo` từ thư mục gốc. Thêm `--minilm` nếu đã cài bộ gói mô hình. Trong notebook, có thể bật từng biến `CHAY_DEMO_A`, `CHAY_DEMO_B`, `CHAY_DEMO_C` ở cuối các phần 2, 3B và 4. Thử [các tình huống minh họa](../KIEM-THU.md) với dữ liệu tự soạn.

Có thể chạy toàn bài từ thư mục học phần bằng lệnh `python chay/chay.py TH06`. Xem [chương trình chạy ngoại tuyến](../chay/chay.py).

## Đối chiếu với giáo trình

Số trang theo số in ở chân trang của giáo trình bản QĐ152 v3. Các con số dưới đây dùng dữ liệu tự soạn với cách chia cố định.

| Mục và trang | Phần trong notebook | Hoạt động và kết quả cần quan sát |
|---|---|---|
| 6.1.3–6.1.6, tr. 186–190 | 1, 2.1–2.3 | Chuẩn hóa Unicode, kiểm tra câu trùng giữa các tập, ghi nguồn và đối chiếu số mẫu từng lớp. |
| 6.2.2–6.2.4, tr. 191–196 | 2.4–2.7 | Chọn C trên tập xác thực. Thử riêng bigram và trọng số lớp khi giữ C bằng 1. Đếm đúng và nhầm sang lớp trung tính. |
| 6.2.5, tr. 196–198 | 2.8 | Chọn ngưỡng theo số bài có thể đọc lại, đánh giá trên tập kiểm tra rồi nạp lại mô hình. Xác suất trước và sau khi lưu phải khớp. |
| 6.3.1–6.3.2, tr. 198–203 | 3A | Từ Bảng 6.9, các ngưỡng từ 0,59 đến 0,63 theo bước 0,01 cùng khớp 9/10. Với 48 bài làm tự soạn, TF-IDF học trên bốn đáp án mẫu và chọn ngưỡng 0,57 trên 24 bài xác thực. |
| 6.3.3, tr. 203–207 | 3B | Xếp hạng 20 mục cho 16 truy vấn. TF-IDF có P@1 bằng 14/16, Hit@3 bằng 1 và MRR@10 xấp xỉ 0,927. |
| 6.4.1–6.4.3, tr. 208–213 | 4.1–4.4 | Tạo hồ sơ từ bình luận. Giấu một phim trong mỗi lượt thử, ứng với 34 lượt đánh giá ít nhất 4 sao. TF-IDF với điểm từ bình luận tìm trúng 25/34 lần ở ba vị trí đầu, 30/34 lần ở năm vị trí đầu. |
| 6.5.1–6.5.4, tr. 213–221 | 5 | Kiểm tra bảng kết quả theo phương án, tập đánh giá và độ đo. Đọc lại CSV vừa ghi để đối chiếu các giá trị. |
| Bảng 6.22, tr. 222 | Cuối 3B | Trong ví dụ thư viện, có ba câu tìm được căn cứ trong kho và một câu thiếu quy định về phí. Với thứ hạng giả định, Hit@2 bằng 2/3 và MRR@2 bằng 0,5 trên ba câu có căn cứ. |

Đối chiếu thêm Bảng 6.10a ở tr. 202 về sai số điểm số, Bảng 6.11a ở tr. 206 về thông báo khác năm và Bảng 6.14a ở tr. 214 về truy hồi song ngữ trong [bài ứng dụng tiếng Việt](../phu-luc/Ung_dung_tieng_Viet.ipynb). Phần 5.1 tính kiểm định McNemar ở Bảng 6.16 và khoảng bootstrap cho hiệu macro-F1 trên ví dụ sáu câu. Đề đồ án ở tr. 221–223.

## Dữ liệu tự soạn

| Phần | Tệp CSV UTF-8 và khóa liên kết |
|---|---|
| 2 | [phan_hoi.csv](../du-lieu/th06/phan_hoi.csv) gồm 75 câu huấn luyện, 25 câu xác thực và 25 câu kiểm tra. Cột `ma` cố định mã câu. Việc phân tập riêng cho TH06 được ghi ở cột `tap`. |
| 3A | [cau_hoi.csv](../du-lieu/th06/cau_hoi.csv) có bốn câu hỏi và đáp án mẫu. [tra_loi.csv](../du-lieu/th06/tra_loi.csv) dùng `ma` để tra câu hỏi và `ma_bai` để nhận diện từng bài. Nhãn 1 là đạt và 0 là chưa đạt. |
| 3B | [hoi_dap.csv](../du-lieu/th06/hoi_dap.csv) và [truy_van.csv](../du-lieu/th06/truy_van.csv) liên kết bằng mã F01–F20. Các mã liên quan tới cùng một truy vấn được phân cách bằng dấu gạch đứng. |
| 4 | [phim.csv](../du-lieu/th06/phim.csv) có 24 phim giả định. [binh_luan.csv](../du-lieu/th06/binh_luan.csv) gồm 50 đánh giá của 10 người xem giả định. Mỗi cặp `nguoi_dung` và `ma` chỉ xuất hiện một lần. |

Mở từ thư mục học phần hoặc thư mục chương để notebook đọc CSV. Nếu chạy ở nơi khác, đặt biến môi trường `KGU_NLP_ROOT` trỏ đến thư mục chứa `du-lieu` hoặc dùng bản dữ liệu nhúng trong notebook. Mỗi ô đọc dữ liệu sẽ cho biết nguồn thực tế.

## Tự thực hành

1. **Phân loại cảm xúc.** Giảm giới hạn đọc lại từ một phần tư xuống một phần mười số câu xác thực. Kiểm tra ngưỡng được chọn trước khi chạy ô kiểm tra cuối.
2. **Chấm bài.** Với vùng xám rộng 0,05 mỗi phía, đếm số câu sai được chuyển đi. Trên 24 bài kiểm tra, TF-IDF khớp 12 bài. Bốn bài chuyển đi đều bị chấm sai nên phần tự động còn 12/20 bài đúng. Đọc bài B21 để tìm nguyên nhân điểm tương đồng cao dù ý trả lời sai.
3. **Tìm kiếm.** Chạy `kiem_tra_tim_kiem("TF-IDF", k=4)` và tìm truy vấn liên quan cả F07 lẫn F08. Giải thích vì sao Recall tăng khi chuyển từ ba sang bốn kết quả dù Hit không đổi.
4. **Gợi ý phim.** So sánh `doi_chieu_goi_y(3)` và `doi_chieu_goi_y(5)`. Tìm lần thử mà danh sách theo bình luận và danh sách theo số sao khác nhau. Vì sao không nên dùng điểm từ điển để chọn phim cần giấu?

## Tệp sinh ra khi chạy

Phần 2 ghi `phan_tich_loi_huong1.csv` và gói mô hình `do_an_nlp/goi_cam_xuc_th06.joblib`. Đọc gói bằng `du_doan_tu_tep` sau khi nạp với joblib. Chỉ nạp tệp từ nguồn tin cậy. Phần 5 tạo bảng `do_an_nlp/ket_qua.csv`, mẫu README và danh sách phiên bản thư viện. Nếu một tệp đã có, notebook thêm số vào tên để giữ bản cũ.
