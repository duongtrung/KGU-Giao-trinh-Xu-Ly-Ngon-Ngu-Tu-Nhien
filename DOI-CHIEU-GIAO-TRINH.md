# Đối chiếu giáo trình với bài thực hành

Các số trang dưới đây là **số in trên trang** của *Giáo trình Xử lý ngôn ngữ tự nhiên*, QĐ152, bản v3. Chẳng hạn, trang in 201 là trang thứ 217 trong tệp PDF. Cột giữa chỉ vị trí trong notebook. Hãy chạy các ô từ đầu đến vị trí đó với dữ liệu đi kèm và giữ nguyên cấu hình mặc định.

[Tra tên tệp](TRA-TEN-TEP.md) · [Kiểm chứng phép tính](phu-luc/Kiem_chung_NLP_v2.ipynb) · [Ứng dụng tiếng Việt](phu-luc/Ung_dung_tieng_Viet.ipynb)

## Từ kiến thức trong sách đến kết quả chạy

| Mục, bảng và trang in | Bài thực hành | Kết quả để tự kiểm tra |
|---|---|---|
| 1.3.3–1.3.5, tr. 19–24 và thực hành tr. 39 | [TH01](chuong-01-tong-quan/TH01_Phan_tich_quy_trinh_bai_toan_NLP.ipynb) · Phần 3, bước 2–9 | Chia 80 bình luận thành 56 câu huấn luyện và 24 câu kiểm tra. Dự đoán theo lớp đa số đúng 12 câu, bộ luật đúng 23 câu, Naïve Bayes đúng 16 câu. Người viết luật đã xem các câu kiểm tra, nên cần một tập mới để so sánh công bằng. |
| 1.3.6, tr. 24–26 và 1.5.3, tr. 36–38 | TH01 · Phần 3, bước 10 và Phần 5 | M02 và M03 rỗng sau xử lý. M04 vẫn có chữ nhưng không có đặc trưng đã học. Cả ba trường hợp đều cần được xem lại. |
| 2.2.2–2.2.4, tr. 48–52 và 2.4.2, tr. 59–61 | [TH02](chuong-02-tien-xu-ly/TH02_Tien_xu_ly_va_vec_to_hoa_van_ban.ipynb) · Phần 1–2 | Kiểm tra DL2, NN1 và SP4 trước và sau NFC. “50k” và “50 k” cùng được đổi thành `<tiền>`, còn “k tốt” thành “không tốt”. |
| 2.3.4, Hình 2.1, tr. 57 | TH02 · Phần 3 | Hai cách tách chỉ trùng khoảng [0, 2). F1 bằng 1/3 và giảm còn 1/4 nếu tách rời cả năm tiếng. |
| 2.5.2, tr. 64–66 và 2.6.3, Bảng 2.14–2.16, tr. 67–68 | TH02 · Phần 5–6 | Hai câu đảo vị trí từ “không” có cosine unigram bằng 1. Giữ dấu phẩy và dùng cả bigram, mỗi câu có 11 đặc trưng, trong đó 8 đặc trưng chung. Trong ví dụ TF-IDF, IDF của “tôi” bằng 0 theo công thức của sách. |
| 2.7.2–2.7.3, tr. 72–74 và thực hành tr. 75 | TH02 · Phần 7–8 | Bảng 2.18 xếp d1, d3, d2. Ở cấu hình E, truy vấn “mùa thi” cho điểm DL5 xấp xỉ 0,31025 và GD6 xấp xỉ 0,30819. Xếp hạng trước khi làm tròn. |
| 3.3.2–3.3.4, Bảng 3.7 và Hình 3.1, tr. 88–92 | [TH03](chuong-03-mo-hinh-ngon-ngu/TH03_Mo_hinh_ngon_ngu_N_gram.ipynb) · Phần 1 | Cây bigram có 5 lá, tổng xác suất bằng 1. Câu “bạn học tiếng_Anh” có xác suất 1/12 theo bigram và 0 theo trigram MLE. |
| 3.4.4–3.4.5, tr. 97–101 và thực hành tr. 107 | TH03 · Phần 4.3 | Khi thiếu lịch sử trigram “bài về”, hai trọng số còn lại được chuẩn hóa thành 1/3 và 2/3. Trên kho bốn câu, Kneser–Ney cho “lập_trình” xác suất 0,40 sau “thích” và 0,20 sau lịch sử chưa gặp. |
| 3.5.1, Hình 3.2, tr. 101–103 và 3.5.3–3.5.5, tr. 104–107 | TH03 · Phần 1, 5 và 6.2 | Với hai câu của Bảng 3.18, perplexity bằng 5,30 cho bigram và 8,39 cho unigram cộng một. Trên kho 144 câu, kiểm tra vì sao Viterbi chọn “thầy giao bài tập về nhà” nhưng không thể chọn “mới” khi danh sách ứng viên chỉ có “mỗi”. |
| 4.3.4, tr. 123–124 và 4.4.1–4.4.3, tr. 125–130 | [TH04](chuong-04-phan-lop/TH04_Phan_lop_van_ban_tieng_Viet.ipynb) · Phần 1.1–1.2 | Với Bảng 4.6, Naïve Bayes cho xác suất tích cực xấp xỉ 0,512. Trong hồi quy logistic nhị phân, đọc `classes_` trước khi giải thích hệ số dương. Với thứ tự `['+', '-']`, hệ số dương ủng hộ nhãn `-`. |
| 4.5.3–4.5.5, tr. 133–136 và thực hành tr. 143–145 | TH04 · Phần 2–6 và 8.2 | Bộ mẫu có 74 câu huấn luyện, 19 câu xác thực và 32 câu kiểm tra. Phương án đa số cho macro-F1 xác thực khoảng 0,179. Lưới tám cấu hình ở Phần 3 chỉ dùng 74 câu huấn luyện. Macro-F1 kiểm định chéo 0,487, xác thực 0,597 và kiểm tra 0,542. |
| 4.6.3, Hình 4.6, tr. 137–140 và 4.6.5, Bảng 4.20, tr. 143 | TH04 · Phần 1.3 | Trên **10 thư**, bốn ngưỡng 0,70, 0,50, 0,40 và 0,30 cho chi phí 31, 11, 2 và 3. Ngưỡng 0,40 cho TP = 5, FP = 2, FN = 0, F1 = 5/6 và chi phí 2. Ví dụ ROC dùng **8 thư khác**, AUC bằng 14/16. |
| 5.1.3, tr. 151–154 và 5.1.5, tr. 154–156 | [TH05](chuong-05-embedding-transformer/TH05_Embedding_Transformer_LLM.ipynb) · Phần 2–4 | Hoán đổi cùng hai trục cho mọi vec-tơ của Bảng 5.2 vẫn giữ nguyên cosine. Trên 16 cặp câu tự soạn, TF-IDF theo tiếng xếp cặp cùng nghĩa cao hơn trong 4/64 phép so sánh. |
| 5.2.2–5.2.4, Hình 5.5, tr. 157–162 | TH05 · Phần 5.1–5.2 | Hàng đầu của đầu ra attention ở Bảng 5.8 xấp xỉ (0,802 và 0,599). Khi dùng mặt nạ nhân quả, đổi token thứ ba không làm thay đổi hai hàng đầu. |
| 5.4.2–5.4.3, tr. 172–177 và thực hành tr. 179–181 | TH05 · Phần 6.4–6.5 và 7 | Thử 4 cấu hình trên 12 câu xác thực. Mẫu kiểm tra `kt30` lấy tối đa 10 câu mỗi lớp, nên trong bộ mẫu chỉ có 28 câu. Chế độ ngoại tuyến dùng LSA ký tự và luật mô phỏng. Xem `LOAI_EMB` và `LOAI_LLM` trước khi báo cáo. |
| 6.1.4, tr. 186–188 và 6.2.2–6.2.5, tr. 191–198 | [TH06](chuong-06-ung-dung/TH06_Ung_dung_NLP.ipynb) · Phần 2 | Theo cột `tap`, có 75 câu huấn luyện, 25 câu xác thực và 25 câu kiểm tra. Sau khi nạp lại mô hình, các xác suất trên những câu đối chiếu phải khớp với kết quả trước khi lưu. |
| 6.3.2, Bảng 6.9–6.10 và Đoạn mã 6.5, tr. 199–201 | TH06 · Phần 3A | Với **10 điểm minh họa** của Bảng 6.9, năm ngưỡng 0,59–0,63, cách nhau 0,01, đều khớp 9/10. Notebook chọn giá trị giữa là 0,61. Với **48 bài làm tự soạn**, xem phép tính riêng bên dưới. |
| 6.3.3, tr. 203–207 | TH06 · Phần 3B | Trên 16 truy vấn và 20 mục hỏi đáp, TF-IDF có P@1 bằng 14/16, Hit@3 bằng 1 và MRR@10 xấp xỉ 0,927. |
| 6.4.2–6.4.3, tr. 208–213 | TH06 · Phần 4.2–4.4 | Trong 50 bình luận có 34 lượt đánh giá từ 4 sao. Lần lượt giấu từng phim ở các lượt đó. TF-IDF dùng điểm từ bình luận tìm trúng 25/34 lần trong ba vị trí đầu. |
| 6.5.1–6.5.4, tr. 213–221 | TH06 · Phần 5 | Đọc lại `ket_qua.csv` và kiểm tra từng phương án, tập đánh giá, độ đo và giá trị. Các hướng đã chạy mới có kết quả trong bảng. |

## Ba phép thử chấm bài ở mục 6.3.2

[TH06, Phần 3A](chuong-06-ung-dung/TH06_Ung_dung_NLP.ipynb) giữ riêng ba nguồn số liệu. Khi đối chiếu, xem số bài trước khi so sánh ngưỡng.

| Trang in | Dữ liệu | Quyết định và kết quả |
|---|---|---|
| 199–201 | Mười điểm ở Bảng 6.9 | Năm giá trị trên lưới phần trăm từ 0,59 đến 0,63 cùng đạt 9/10. Nếu lấy giá trị đầu là 0,59. Nếu lấy ở giữa như TH06 là 0,61. |
| 201 | [Bốn đáp án](du-lieu/th06/cau_hoi.csv) và [48 bài làm](du-lieu/th06/tra_loi.csv) | Chỉ học IDF trên đáp án mẫu. Chọn 0,57 trên 24 bài xác thực rồi áp dụng cho 24 bài kiểm tra. Khớp 12/24 trước khi chuyển bài cho người đọc. |
| 202 | [Bốn bài chấm theo thang 10](du-lieu/ung-dung/diem-bai-lam.csv) | MAE của A và B lần lượt là 0,50 và 1,75. Dùng VN08 để thay ngưỡng đạt mà vẫn giữ điểm. |

Với ngưỡng 0,57, chương trình chuyển các bài có điểm từ 0,52 đến dưới 0,62. Cả bốn bài chuyển đi đều thuộc 12 bài máy chấm sai. Vì vậy, 20 bài còn lại vẫn có đủ 12 bài đúng. Có thể kiểm tra bằng `thong_ke_vung_xam(tl_test, "TF-IDF", 0.05)` sau khi chạy phần kiểm tra.

Bài **B21** nêu rằng một từ xuất hiện trong nhiều văn bản khác sẽ có trọng số cao. Giữ nguyên số văn bản trong kho và tần suất từ ở văn bản đang xét, khi số văn bản chứa từ tăng thì IDF giảm. B21 dùng nhiều từ giống đáp án nhưng lập luận ngược. Điểm 0,795 vượt cả vùng xám nên máy vẫn cho đạt. Đây là một lỗi cần đọc lại khi đánh giá cách chấm bằng cosine.

## Theo một yêu cầu gia hạn sách qua sáu chương

| Bảng và trang in | Vị trí | Điều cần quan sát |
|---|---|---|
| 1.29, tr. 40 | TH01 · Cuối Phần 5 | Trong năm tin, T1 và T4 là yêu cầu gia hạn. T2 hỏi mượn thêm tài liệu khác. |
| 2.21, tr. 76 | TH02 · Cuối Phần 8 | Với hai câu rút gọn từ T1 và T2, bỏ “hôm” và “cuốn” làm cosine unigram tăng từ 0,75 lên 1. |
| 3.21, tr. 109 | TH03 · Cuối Phần 6 | Trên bốn lượt lời minh họa, xác suất của “truyện” sau “thêm” là 1/2, sau “mượn thêm” là 2/3. |
| 4.22, tr. 145 | TH04 · Cuối Phần 8 | Hai luật cùng đúng 2/5 tin, song thủ thư phải đọc 3 tin theo luật A và 5 tin theo luật B. |
| 5.22, tr. 181 | TH05 · Cuối Phần 6 | Phản hồi thứ ba đúng cấu trúc JSON và trích đúng văn bản nhưng bỏ qua điều kiện có người đặt trước. |
| 6.22, tr. 222 | TH06 · Cuối Phần 3B | Với thứ hạng giả định, Hit@2 bằng 2/3 trên ba câu có căn cứ. Khi tính cả câu hỏi về phí, chỉ 1/4 câu trả lời đúng. |

## Mốc kiểm tra trong bài KT

Mở [notebook kiểm chứng](phu-luc/Kiem_chung_NLP_v2.ipynb) rồi chạy ô chuẩn bị. Tên tệp được giữ theo trang 39, nội dung đã cập nhật cho v3.

| Mục và trang in | Vị trí trong phụ lục | Phép kiểm tra |
|---|---|---|
| 1.3.6, tr. 24–26 và 1.5.3, tr. 36–38 | Kiểm chứng · Phần 1 | Bảy câu cho cùng một vec-tơ. Đổi “nhanh” thành “chậm” mới làm thay đổi đặc trưng trong phép thử đối chứng. |
| 2.2.2, tr. 48–49 và 2.7.3, tr. 74 | Kiểm chứng · Phần 2 | Kiểm tra “Quý khách” khi đổi vị trí dấu. Hai thông báo học phí có thể trùng vec-tơ khi bộ tách bỏ chữ số đơn. |
| 3.3.4, tr. 90–92 và 3.4.5, tr. 98–101 | Kiểm chứng · Phần 3 | Cặp “bạn học” đã gặp nhưng bộ ba “bạn học tiếng_Anh” có số đếm bằng 0. So với trường hợp thiếu hẳn lịch sử. |
| 4.6.3, tr. 138–140 và 4.6.5, tr. 143 | Kiểm chứng · Phần 4 | So sánh 0,39 và 0,40 trên mười thư. Hai ngưỡng chặn cùng bảy thư. |
| 5.2.3, tr. 158–160 | Kiểm chứng · Phần 5 | Với hai đầu attention minh họa, phép chiếu đổi hàng đầu từ (0,7311 và 0,5) thành (0,5 và 0,7311). |
| 6.3.2, tr. 201, 6.4.3, tr. 211–212 và 6.5.2, tr. 215–217 | Kiểm chứng · Phần 6 | Phân biệt ngưỡng 0,58 và giá trị máy tính lưu hơi lớn hơn 0,58. Đối chiếu 34 lượt từ 4 sao với 35 lượt có điểm từ điển dương. Khi thiếu một lớp, macro-F1 của mẫu thử giảm từ 1 xuống 2/3 nếu tính đủ ba lớp và quy điểm lớp vắng mặt bằng 0. |

## Mười tình huống ứng dụng tiếng Việt

Mở [bài VN](phu-luc/Ung_dung_tieng_Viet.ipynb). Các mã từ VN01 đến VN10 là vị trí trong một notebook. Dùng lệnh `python chay/chay.py VN` để chạy cả mười. [Danh mục nguồn](phu-luc/README.md) tách các bài nghiên cứu với thông tin do đơn vị triển khai giới thiệu.

| Mã | Mục và trang in | Thực hành | Kết quả đối chiếu |
|---|---|---|---|
| VN01 | 1.4.5 · Bảng 1.24a, tr. 32 | ViMD. Tính WER trước và sau khi tinh chỉnh. | Nhóm Trung giảm 2,07 điểm phần trăm và nhóm Nam tăng 0,27 điểm phần trăm. |
| VN02 | 1.5.1, tr. 33–34 | So sánh một lịch lớp học bằng tiếng Việt và tiếng Hàn. | Ở lớp L2, hai bản cùng ghi B12 trong khi phòng đúng là B14. |
| VN03 | 2.4.2 · Bảng 2.9a, tr. 60–61 | Đọc kết quả ViKhoMT và thử đổi đơn vị đo. | 350 cm bằng 3,5 m. Giữ riêng 3,5 m² và chuyển 1.011 m cho người đọc. |
| VN04 | 3.5.1 · Bảng 3.17a, tr. 102–103 | So sánh hai hệ thống chép lời và hai cách tính WER. | Thứ tự đảo khi đổi cách chấm. Sai số đo “ba” thành “hai” vẫn cho WER bằng 1/4. |
| VN05 | 4.2.1 · Bảng 4.3a, tr. 117 | Thay biểu tượng bằng mô tả trên ViGoEmotions. | Macro-F1 của PhoBERT-base-v2 tăng 3,05 điểm, của ViSoBERT giảm 0,32 điểm trên thang 100. |
| VN06 | 5.3.4 · Bảng 5.15a, tr. 170–171 | Đối chiếu DRiLL và ViLegalLM, sau đó xem từng lượt tìm và đọc. | Trong mười câu tự soạn, tỉ lệ đúng khi có căn cứ là 6/8. Tỉ lệ đúng kèm căn cứ là 6/10. |
| VN07 | 5.4.2 · Bảng 5.17a, tr. 174 | Đối chiếu lời giải thích thành ngữ trong VIVID khi thêm ba ví dụ. | Vistral-7B-Chat tăng 0,35 điểm. GPT-4o giảm 0,42 điểm trên thang 0–5. |
| VN08 | 6.3.2 · Bảng 6.10a, tr. 202 | Tách kết quả chấm Toán rời rạc với bốn bài giả định. | Ở ngưỡng 5, hai chương trình đều khớp 3/4. Ở ngưỡng 7, A khớp 4/4 và B khớp 3/4. |
| VN09 | 6.3.3 · Bảng 6.11a, tr. 206–207 | Tra cứu theo năm và tên thủ tục trên sáu thông báo. | Ba cách tìm cho Q1 lần lượt trả A, F, B. Q7 không có thông báo đúng năm. |
| VN10 | 6.5.1 · Bảng 6.14a, tr. 214–215 | Chọn số kết quả khi tìm câu Ba Na – Việt. Đổi mẫu số khi chấm trợ lý. | Chênh lệch ước tính +84 và −164 lượt ở hai mức k. Trợ lý giả định trả đúng 72/80 trong 100 yêu cầu. |
