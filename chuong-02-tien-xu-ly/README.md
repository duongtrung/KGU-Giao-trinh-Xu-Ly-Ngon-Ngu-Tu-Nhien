# Chương 2. Tiền xử lý và biểu diễn văn bản

**QĐ152 v3 · TH02 · 6 tiết, 2 buổi · CLO2, CLO6**  
[Mở notebook TH02](TH02_Tien_xu_ly_va_vec_to_hoa_van_ban.ipynb) · [Dữ liệu thực hành](../du-lieu/th02/) · [Xem lại Chương 1](../chuong-01-tong-quan/README.md)

Vì sao tìm “mùa thi” lại thấy một bài về du lịch biển đảo đứng đầu? Hãy theo dấu một truy vấn từ văn bản gốc đến từng cột TF-IDF và kiểm tra xem thay đổi nào làm đảo thứ hạng.

## Chuẩn bị

Mở notebook trong Jupyter hoặc tải riêng tệp `.ipynb` lên Colab. Chạy lần lượt từ Phần 0. Mặc định `DUNG_UNDERTHESEA = False` để dùng từ điển có sẵn trên CPU, không tải mô hình. Nếu bật công cụ tùy chọn, hãy ghi rõ công cụ khi so sánh kết quả tách từ.

Notebook tìm dữ liệu từ thư mục gốc hoặc thư mục chương và dùng bản nhúng nếu không tìm thấy CSV. Hai tệp UTF-8 đều là dữ liệu tự soạn. Các địa chỉ, giá trị số và thời hạn chỉ phục vụ minh họa.

Trong Jupyter hoặc Colab, nếu chưa cài, hãy chạy `%pip install underthesea==9.5.0` trong một ô riêng. Khởi động lại hạt nhân, đặt `DUNG_UNDERTHESEA = True` ở Phần 0 rồi chạy lại toàn bài. So sánh F1 trên năm câu của Phần 3.4. Đến Phần 8, đối chiếu hai cách tách của cấu hình C trên cùng 12 truy vấn. Nếu gặp lỗi khi bật công cụ, hãy kiểm tra môi trường hoặc đặt lại `False` rồi chạy từ đầu.

| Tệp | Cách đọc |
|---|---|
| [van_ban.csv](../du-lieu/th02/van_ban.csv) | 24 văn bản, mỗi chủ đề 6 văn bản. Cột `id` là mã duy nhất, `chu_de` là chủ đề, `van_ban` là nội dung. DL2, NN1, SP4 được lưu ở dạng NFD để thực hành Unicode |
| [truy_van.csv](../du-lieu/th02/truy_van.csv) | 12 câu trong `truy_van`. Cột `ma_lien_quan` liệt kê mã của các văn bản được xem là phù hợp, phân cách bằng dấu gạch đứng. Truy vấn đầu chấp nhận cả GD1 và GD5 |

## Lộ trình thực hành

Số trang là số in trên trang giáo trình. Buổi 1 làm Phần 0–4. Buổi 2 làm Phần 5–9 và dùng Phần 10 để tự kiểm tra.

| Mục và trang | Hoạt động trong notebook | Kết quả cần đối chiếu |
|---|---|---|
| 2.1.1–2.1.3, tr. 44–47 và mục 2.2.2, tr. 49 | Phần 1, thống kê trước và sau NFC | Dạng tổ hợp có thể làm mẫu tách tiếng cắt vụn một tiếng dù văn bản nhìn vẫn đúng |
| 2.2.1–2.2.4, tr. 47–52 | Phần 2, đối chiếu văn bản trước và sau chuẩn hóa | “50k” và “50 k” cùng thành `<tiền>`, “k tốt” thành “không tốt”. Chuẩn hóa lần hai giữ nguyên kết quả trên các mẫu thử |
| 2.3.1–2.3.4, tr. 52–57 | Phần 3, tách câu, so khớp hai chiều, tính F1 | Dấu chấm sau địa chỉ web vẫn có thể kết thúc câu. Khi chấm tách từ, phải so cả vị trí xuất hiện. Kiểm tra F1 bằng 1/3 và 1/4 với Hình 2.1 |
| 2.4.1–2.4.2, tr. 58–61 | Đầu Phần 4, đọc và đối chiếu số đo ở Bảng 2.9a | 350 cm bằng 3,5 m. Phân biệt m với m². Chuyển chuỗi có dấu chấm cho người đọc xem lại |
| 2.4.3–2.4.4, tr. 61–62 | Phần 4, thử bỏ từ dừng và đo tỉ lệ ngoài từ vựng | Dùng 18 văn bản lập từ vựng, 6 văn bản đo OOV. Kiểm tra tác dụng của từ “không” |
| 2.5.1–2.5.3, tr. 62–66 | Phần 5, lập ma trận đếm và xét thứ tự từ | Hai câu về phim có cosine 1 khi dùng unigram. Khi giữ dấu phẩy và thêm bigram, mỗi câu có 11 đặc trưng, chung 8 |
| 2.6.1–2.6.4, tr. 66–70 | Phần 6, tái hiện Bảng 2.14–2.16, đối chiếu Hình 2.2 | Theo công thức giáo trình, IDF của “tôi” bằng 0. Đối chiếu với cách thư viện cộng 1 vào IDF |
| 2.7.1–2.7.3, tr. 71–74 | Phần 7, tính cosine, xếp hạng và so sánh thông báo học phí | Bảng 2.18 xếp d1, d3, d2. Hai hạn nộp khác học kỳ và tháng vẫn có thể cho cosine 1 nếu mất các chữ số đơn. Khi giữ học kỳ và ngày nộp, điểm còn khoảng 0,736 |
| Thực hành, tr. 75–76 | Phần 7.3 và Phần 8, đối chiếu sáu cấu hình trên 12 truy vấn | Cấu hình B xếp GD6 đầu khi tìm “mùa thi”. Với E, DL5 đạt khoảng 0,31025 và GD6 đạt 0,30819. Làm tròn cả hai thành 0,31 trước khi xếp hạng sẽ che mất chênh lệch |
| Bảng 2.21, tr. 76 | Cuối Phần 8, so sánh hai tin mượn sách từ TH01 | Giữ “hôm” và “cuốn” cho cosine unigram 0,75. Bỏ cả hai làm điểm tăng lên 1 dù ý định khác nhau |

Để thử thêm các ví dụ tiếng Việt và đối chiếu thông báo theo năm, mở [notebook ứng dụng](../phu-luc/Ung_dung_tieng_Viet.ipynb).

Trong Phần 8, cả 24 văn bản đều thuộc kho cần tìm kiếm. Chỉ dùng `transform` cho truy vấn. Với dữ liệu gốc, cấu hình A có P@1 bằng 0,75 và MRR bằng 0,806. Cấu hình B có P@1 xấp xỉ 0,92 và MRR xấp xỉ 0,917. Mười hai truy vấn giúp so sánh cấu hình trên kho này. Muốn đánh giá lại sau khi đã chọn cấu hình, cần các câu hỏi mới.

Khi giữ nguyên 24 văn bản và 12 truy vấn, cấu hình C tìm đúng ở vị trí đầu cho 10 câu với từ điển và 11 câu với underthesea 9.5.0. Hãy xem truy vấn “lịch sử” trong bảng `so_sanh_c`. Ở DL4, từ điển ghép thành `di_tích_lịch_sử`, còn công cụ giữ `lịch_sử` thành một từ riêng. Có thể dùng ví dụ này để giải thích việc thứ hạng thay đổi dù kho văn bản vẫn như cũ.

## Tự làm và tự kiểm tra

1. Ở Phần 9, Bài 1, làm Câu 2.10 và 2.11, trang 77–78. Tính tay trước rồi đối chiếu ma trận và thứ hạng bằng mã.
2. Ở Bài 2–3, thêm ít nhất bốn văn bản có mã riêng và hai truy vấn có đáp án trên bản sao. Thử một cấu hình mới, giữ cùng kho và cùng truy vấn cho mọi cấu hình.
3. Dùng bảng chi tiết để trả lời Quan sát 10 và Bài 4. Chỉ ra một truy vấn thay đổi thứ hạng, đặc trưng gây thay đổi và giới hạn của kết luận.
4. Đối chiếu Bảng 2.20, hoàn thành các câu quan sát, Phần 10 và khai báo sử dụng AI nếu có. Chạy lại từ đầu rồi lưu `TH02_<MSSV>_<HoTen>.ipynb`.
