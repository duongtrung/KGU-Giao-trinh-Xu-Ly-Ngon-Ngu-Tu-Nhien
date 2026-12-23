# Chương 1. Tổng quan về xử lý ngôn ngữ tự nhiên

**QĐ152 v3 · TH01 · 2 tiết · CLO1, CLO6**  
[Mở notebook TH01](TH01_Phan_tich_quy_trinh_bai_toan_NLP.ipynb) · [Dữ liệu thực hành](../du-lieu/th01/) · [Tiếp sang Chương 2](../chuong-02-tien-xu-ly/README.md)

Khi nhận được “Không hài lòng”, bộ luật có thể báo tích cực. Khi nhận được “???”, mô hình vẫn có thể trả về một nhãn. Trong bài này, bạn lần theo từng quyết định từ câu gốc đến kết quả, rồi xác định khi nào cần chuyển bình luận cho người đọc.

## Cách chạy

1. Mở notebook bằng Jupyter hoặc tải riêng tệp `.ipynb` lên Google Colab. Dùng CPU, chạy các ô từ trên xuống bằng **Run all**. Phần bắt buộc chạy ngoại tuyến sau khi cài môi trường Python.
2. Xem dòng thông báo nguồn dữ liệu ở Bước 2. Khi chạy từ thư mục gốc hoặc thư mục chương, notebook đọc các tệp CSV bên dưới. Nếu không thấy tệp, notebook dùng bản nhúng tương ứng.
3. Giữ nguyên thứ tự 80 dòng và `SEED = 42` để so sánh với giáo trình. Dùng bản sao khi thử thay nhãn hoặc thêm bình luận.

**Bài 4 nâng cao** · Có thể cài `underthesea==9.5.0` bằng Python của môi trường đang dùng. Trong Jupyter hoặc Colab, chạy `%pip install underthesea==9.5.0` trong một ô riêng nếu chưa cài, khởi động lại hạt nhân, đặt `DUNG_UNDERTHESEA = True` ở Phần 0 và chạy lại. Cuối Phần 6, đối chiếu ba câu với thuật toán từ điển. Hãy kiểm tra riêng trường hợp hai công cụ đồng ý nhưng vẫn khác đáp án của Hình 2.1.

| Tệp CSV tự soạn, mã hóa UTF-8 | Nội dung | Vị trí sử dụng |
|---|---|---|
| [binh_luan.csv](../du-lieu/th01/binh_luan.csv) | 80 dòng gồm `van_ban` và `nhan`, mỗi lớp 40 bình luận | Phần 3, các bước 2–10 |
| [tin_thu_vien.csv](../du-lieu/th01/tin_thu_vien.csv) | 5 tin có `ma`, `tin`, `can_chuyen`. Nhãn 1 chỉ yêu cầu cần chuyển cho thủ thư để gia hạn | Cuối Phần 5 |

## Đối chiếu giáo trình

Số trang là số in trên trang giáo trình. Các kết quả dưới đây dùng dữ liệu gốc.

| Mục và trang | Hoạt động trong notebook | Kết quả cần đối chiếu |
|---|---|---|
| 1.1.3, tr. 5–9 và 1.2.2, tr. 11–13 | Phần 1, đếm câu, tiếng và tần suất | Phân biệt số lần xuất hiện với số tiếng khác nhau |
| Bảng 1.10, tr. 13 | Cuối Phần 1, kiểm tra nhãn BIO theo vị trí | Đúng 9/10 nhãn nhưng chỉ đúng trọn vẹn 1/2 thực thể. Ghép hai tiếng “Rạch Giá” vẫn giữ được vị trí địa danh |
| 1.4.2–1.4.5, tr. 27–32 | Phần 2, chuẩn hóa và thử tách từ theo ngữ cảnh | NFC thống nhất hai cách mã hóa. Cần thêm quy tắc cho “hoà” và “hòa”. So sánh hai cách hiểu ở Bảng 1.21 |
| Bảng 1.24a, tr. 32 | Phần 2, đối chiếu WER trên ViMD | Sau tinh chỉnh, cột Trung giảm 2,07 điểm phần trăm, cột Nam tăng 0,27 điểm phần trăm. So sánh 7,5% và 5,5% trên hai nhóm giả định |
| 1.3.1–1.3.4, tr. 17–23 | Phần 3, bước 1–6, rà soát và chia dữ liệu | 56 câu huấn luyện, 24 câu kiểm tra. Khi thêm 6 dòng thử, có 7 dòng cần xem lại vì có cả bản gốc của một câu trùng |
| 1.3.5, tr. 23–24 và thực hành tr. 39 | Phần 3, bước 7–9, phân tích điểm và lỗi | Đoán đa số đúng 12/24, luật đúng 23/24, Naïve Bayes đúng 16/24. Người viết luật đã xem cả tập kiểm tra nên chưa thể kết luận phương án nào tốt hơn trên dữ liệu mới |
| 1.3.6, tr. 24–26 | Phần 3, bước 10 và Phần 4 | M02, M03 rỗng sau xử lý. M04 không có đặc trưng đã học. Cả ba được để trống nhãn khi xử lý riêng và theo đợt |
| 1.5.2–1.5.3, tr. 35–38 | Phần 5, che thông tin và so sánh các câu đối chứng | Bảy câu cho cùng một vec-tơ. Thay “nhanh” bằng “chậm” làm thay đổi các cột. Giải thích vì sao thí nghiệm đầu chưa đủ để đánh giá tính công bằng |
| Bảng 1.29, tr. 40 | Cuối Phần 5, chuyển tin cho thủ thư | Luật A bỏ sót T1. Luật B nhận đủ T1 và T4 nhưng chuyển nhầm T2, T3, T5 |

Để thử thêm các ví dụ về nhận dạng tiếng nói, xem [Ứng dụng NLP tiếng Việt](../phu-luc/Ung_dung_tieng_Viet.ipynb). Khi làm bài tự chọn ở Phần 6, có thể dùng câu hỏi về lớp học thứ bảy ở mục 1.5.1 (trang 34). Hãy xác định cách đối chiếu thông báo gốc với câu trả lời bằng hai ngôn ngữ.

Kết quả chuyển tin được ghi vào `ket_qua_TH01/thu_vien.csv` trong thư mục làm việc. Chạy lại ô này sẽ cập nhật tệp. Dữ liệu đầu vào vẫn được giữ nguyên.

## Tự làm và tự kiểm tra

- **Phần 6, Bài 1–2.** Chọn một bài toán khác ví dụ phân tích cảm xúc. Nêu người dùng, nguồn dữ liệu, đầu vào, đầu ra và cách đánh giá. Vẽ sơ đồ có bước xử lý lỗi.
- **Phần 6, Bài 3.** Tự soạn năm cặp đầu vào và đầu ra, trong đó có ít nhất hai trường hợp khó. Viết 5–10 dòng phân tích rủi ro và cách giảm thiểu. Chỉ dùng dữ liệu giả lập.
- **Phần 7.** Hoàn thành tám câu quan sát, câu hỏi ôn tập và khai báo sử dụng AI nếu có. Chạy lại từ đầu rồi lưu bản `TH01_<MSSV>_<HoTen>.ipynb`. Bài 4 ở Phần 6 là phần mở rộng tùy chọn.

Thử thêm “Em muốn giữ cuốn sách thêm hai ngày”. Cả hai luật có phát hiện yêu cầu này không? Giữ lại ví dụ để đối chiếu với cách biểu diễn thời lượng trong TH02.
