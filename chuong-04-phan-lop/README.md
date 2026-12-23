# Chương 4 · Phân lớp văn bản tiếng Việt

Một phản hồi có thể bị gán sai nhãn cảm xúc nhưng vẫn được chuyển đúng người phụ trách. TH04 tách hai quyết định này để người học đối chiếu ma trận nhầm lẫn, số câu cần đọc và chi phí bỏ sót.

[Mở notebook TH04](TH04_Phan_lop_van_ban_tieng_Viet.ipynb) · [Xem 125 phản hồi mẫu](../du-lieu/th04/phan_hoi.csv) · [Về trang chính](../README.md)

## Cách chạy

1. Mở notebook bằng Jupyter hoặc Google Colab. Dùng Python 3 với NumPy, pandas, Matplotlib và scikit-learn. Chạy từ Phần 0 theo thứ tự.
2. Giữ `DUNG_DU_LIEU_MAU = True` để chạy ngoại tuyến. Tệp CSV UTF-8 có cột `sentence` chứa phản hồi do giảng viên soạn và cột `sentiment` chứa nhãn 0 (tiêu cực), 1 (trung tính), 2 (tích cực). Nếu thiếu tệp, chương trình dùng bản sao trong notebook.
3. Nếu có kết quả [TH01](../chuong-01-tong-quan/README.md), Phần 8 sẽ đối chiếu năm tin nhắn trong `ket_qua_TH01/thu_vien.csv`. Nếu chưa chạy TH01, có thể dùng ngay năm tin nhắn kèm theo.

Muốn thử [UIT-VSFC](https://huggingface.co/datasets/uitnlp/vietnamese_students_feedback), hãy đọc điều kiện sử dụng tại nguồn, kết nối mạng, cài thư viện đọc Parquet như `pyarrow` và đặt `DUNG_DU_LIEU_MAU = False` ở Phần 2. Nếu tải thiếu một tập hoặc gặp dữ liệu sai định dạng, chương trình dừng lại. Để dùng lại 125 câu tự soạn, đặt `DUNG_DU_LIEU_MAU = True` rồi chạy lại từ đầu. Kiểm tra dòng “Nguồn dữ liệu” trước khi diễn giải kết quả. UIT-VSFC có sẵn các tập được công bố. Giữ nguyên cách chia và báo cáo các trường hợp trùng lặp.

## Đối chiếu với giáo trình

Các số trang là số in trong bản QĐ152 v3. Kết quả chia mẫu dưới đây dùng `SEED = 42` và thứ tự ban đầu của tệp CSV.

| Mục và trang | Phần trong TH04 | Hoạt động và kết quả cần đối chiếu | Tự làm |
|---|---|---|---|
| 4.3.3–4.3.4, tr. 122–124 | 1.1 | Với năm bình luận của Bảng 4.6, xác suất hậu nghiệm của lớp tích cực xấp xỉ 0,512, khớp với scikit-learn. | Giải thích vai trò của từ “nhưng”. |
| 4.4.1–4.4.3, tr. 125–130 | 1.2 | Hai láng giềng cùng có cosine 0,750. Trong ví dụ hai nhãn `+` và `-`, hệ số dương ủng hộ nhãn ở vị trí thứ hai trong `classes_`. | Đối chiếu xác suất tính từ sigmoid với `predict_proba`. |
| 4.6.3, tr. 137–140 và 4.6.5, tr. 142–143 | 1.3 | Trên 10 thư, ngưỡng 0,40 cho F1 bằng 10/12 và chi phí 2. Trên nhóm 8 thư riêng, AUC bằng 14/16, tăng lên 14,5/16 khi tạo một cặp hòa. | Thử hai ngưỡng của Câu 4.17 và đổi chi phí bỏ sót. |
| Bảng 4.3, 4.3a, tr. 116–118 | 2 | Đối chiếu thứ tự nhãn. Khi giữ thêm hai biểu tượng cảm xúc, cosine giảm từ 1 xuống khoảng 0,717. | Xem kết quả ViGoEmotions trong [bài tiếng Việt](../phu-luc/Ung_dung_tieng_Viet.ipynb). |
| 4.2.2–4.2.4, tr. 118–121 và thực hành, tr. 144 | 2–3 | Mẫu được chia thành 74, 19 và 32 câu. Luôn chọn lớp tích cực cho macro-F1 xác thực khoảng 0,179. | Tính lại F1 của từng lớp từ số câu đúng. |
| 4.5.3–4.5.5, tr. 133–136 và 4.6.5, tr. 142–143 | 3 và 6 | Lưới tám tổ hợp trong sách chọn unigram, C = 100. Macro-F1 kiểm định chéo 0,487, xác thực 0,597, kiểm tra 0,542. | Tính F1 lớp trung tính từ hàng và cột tương ứng. |
| 4.5.1–4.5.5, tr. 132–136 | 4–5 và 8 | Chọn cấu hình theo tập xác thực. Đối chiếu kết quả với tìm kiếm lưới trên năm phần của tập huấn luyện. | So sánh trung bình và độ lệch chuẩn của từng cấu hình. |
| 4.6.4–4.6.5, tr. 140–143 | 6–7 | Đối chiếu dự đoán ba lớp với quyết định chuyển phản hồi. Tổng đóng góp của các đặc trưng và hiệu độ lệch khớp hiệu điểm hai lớp. | Thử hai câu chỉ khác từ “không” và xác định đặc trưng thay đổi. |
| Bảng 4.22, tr. 145 | Cuối Phần 8 | Hai quy tắc cùng đạt accuracy 0,40 nhưng chuyển lần lượt 3 và 5 tin. | Chọn quy tắc nếu mỗi ca chỉ đọc được ba tin. |
| Câu 4.5 và 4.12, tr. 146–147 | 9–10 | Tính tay rồi thử lại bằng mã Python. | Hoàn thành các ô `TODO`. Bài tập chủ đề dùng dữ liệu UIT-VSFC. |

Kết quả trên 125 phản hồi chỉ để kiểm tra quy trình. Nếu đã dùng lỗi trên tập kiểm tra để điều chỉnh mô hình, cần một tập mới để đánh giá phiên bản sau điều chỉnh.
