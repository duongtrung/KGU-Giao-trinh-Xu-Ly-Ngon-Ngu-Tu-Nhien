# Chương 5. Biểu diễn ngữ nghĩa, Transformer và mô hình ngôn ngữ lớn

Mở [TH05_Embedding_Transformer_LLM.ipynb](TH05_Embedding_Transformer_LLM.ipynb) trong Jupyter hoặc Google Colab. Chạy từ Phần 0 với `TRUC_TUYEN = False`. Buổi đầu có thể dừng sau Phần 5. Buổi sau dùng lại kết quả đã tính để làm các Phần 6–8. Nếu mở phiên mới, chạy lại từ đầu.

Bản ngoại tuyến dùng LSA trên N-gram ký tự và một bộ luật mô phỏng đầu ra. Để chạy cả MiniLM, XLM-R và Qwen, [cài các gói tùy chọn](../CAI-DAT.md) và đặt `TRUC_TUYEN = True`. Nếu chỉ cần điền từ, giữ `TRUC_TUYEN = False` và đặt `CHAY_MLM = True`. Chọn riêng `DUNG_UIT_VSFC = True` khi cần dữ liệu UIT-VSFC. Chạy lại từ đầu rồi kiểm tra `NGUON`, `LOAI_EMB` và `LOAI_LLM`. Phần 6.5 báo cáo cả kết quả đọc toàn bộ câu trả lời và kết quả sau khi bỏ khung mã Markdown. Kiểm tra cả tên trường, kiểu và giá trị trước khi kết luận.

Có thể chạy toàn bài từ thư mục học phần bằng lệnh `python chay/chay.py TH05`. Xem [chương trình chạy ngoại tuyến](../chay/chay.py).

## Đối chiếu với giáo trình

Số trang dưới đây theo số in ở chân trang của giáo trình bản QĐ152 v3.

| Mục và trang | Phần trong notebook | Hoạt động và kết quả cần quan sát |
|---|---|---|
| 5.1.3, tr. 151–153 | 2.1 | Tái hiện Bảng 5.2. Đổi trục tọa độ đồng thời cho mọi từ, ma trận cosine vẫn giữ nguyên. |
| 5.1.4–5.1.5, tr. 154–156 và tr. 180 | 2.2, 3, 4 | So sánh 16 cặp câu rồi xếp hạng 24 văn bản cho 10 truy vấn. Với TF-IDF từng tiếng, 4 trong 64 lần so sánh cho cặp cùng nghĩa điểm cao hơn, không có điểm hòa. AUC bằng 0,0625 trên bộ ví dụ này. |
| 5.2.2–5.2.4, tr. 157–162 | 5.1–5.2 | Đối chiếu hàng đầu của Bảng 5.8 với đầu ra xấp xỉ (0,802 và 0,599). Ghép hai đầu rồi đổi cột theo Hình 5.3. So sánh hai ma trận 2 × 2 và 2 × 3 của Hình 5.5. |
| 5.3.1–5.3.4, tr. 164–171 | 6.1–6.3, 6.6 | So sánh hai bộ phân lớp trên tập xác thực. Đối chiếu phân phối xác suất và tần suất lấy mẫu với Bảng 5.13. |
| 5.4.1–5.4.3, tr. 171–177 | 6.4–6.5, 7 | Thử bốn cấu hình trên 12 câu xác thực. Đối chiếu nhãn, định dạng và giá trị từng trường JSON. Chọn một prompt mỗi nhóm trước lần kiểm tra cuối. |
| 5.5.2–5.5.3, tr. 177–179 và Bảng 5.22, tr. 181 | 6.6, 8 | Kiểm tra câu trả lời về gia hạn sách. Có thể trích đúng một cụm trong thông báo nhưng kết luận sai vì bỏ qua điều kiện đặt trước. |

Đề thực hành và tiêu chí nộp bài ở tr. 179–181. Sau Bảng 5.15a, tính tỉ lệ đúng khi đã tìm được căn cứ và tỉ lệ đúng trên cả mười lượt hỏi. Trong [bài ứng dụng tiếng Việt](../phu-luc/Ung_dung_tieng_Viet.ipynb), dùng điểm VIVID của Bảng 5.17a để giải thích tại sao cần ghi rõ mô hình và số ví dụ trước khi nhận xét về tác dụng của few-shot.

## Dữ liệu tự soạn

| Tệp | Cách sử dụng |
|---|---|
| [phan_hoi.csv](../du-lieu/th05/phan_hoi.csv) | 125 phản hồi. Cột `ma` xác định câu, `tap` giữ nguyên 75 câu huấn luyện, 12 câu xác thực và 38 câu kiểm tra. Nhãn 0, 1, 2 lần lượt là tiêu cực, trung tính, tích cực. |
| [cap_cau.csv](../du-lieu/th05/cap_cau.csv) | 8 cặp cùng nghĩa và 8 cặp khác nghĩa. Cột `cung_nghia` nhận 1 hoặc 0. |
| [kho_van_ban.csv](../du-lieu/th05/kho_van_ban.csv) | 24 văn bản có mã duy nhất. |
| [truy_van.csv](../du-lieu/th05/truy_van.csv) | Mỗi truy vấn có một mã `dich` trỏ đến kho văn bản. |

Notebook đọc CSV UTF-8 khi chạy từ thư mục học phần hoặc thư mục chương. Nếu khởi chạy ở nơi khác, có thể đặt biến môi trường `KGU_NLP_ROOT` trỏ đến thư mục chứa `du-lieu`. Khi chỉ có tệp notebook, dữ liệu có sẵn bên trong được dùng thay thế. Không cần tải dữ liệu bên thứ ba để chạy thử.

## Tự thực hành

1. Trước khi chạy lại Phần 3, dự đoán tác dụng của bigram với cặp câu đảo vai mèo và chuột. Đổi riêng đặc trưng rồi đối chiếu hai điểm cosine.
2. Ở Phần 5.1, thay token thứ hai. Xác định hàng nào của đầu ra còn được bảo đảm giữ nguyên.
3. Dùng lỗi của `xt12` để sửa prompt ở Bài 4. Giữ nguyên mã ví dụ. Đọc `NHAT_KY` để xác nhận bốn cấu hình dùng chung các câu xác thực.
4. Sau khi chốt phương án, chạy ô cuối của Phần 7 một lần. Mẫu `kt30` lấy tối đa 10 câu mỗi lớp, nên với dữ liệu tự soạn có 28 câu gồm 10 tiêu cực, 8 trung tính và 10 tích cực. Dùng cùng 28 mã cho hai prompt và hai bộ phân lớp. Nếu mô phỏng cho hai prompt cùng kết quả, hãy giải thích bằng cách đọc hàm `hoi_llm`.
