# Chương 3 · Mô hình ngôn ngữ

Một mô hình học từ bốn câu có thể sinh ra câu thứ năm như thế nào? Hãy bắt đầu ở cây xác suất trong Phần 1, rồi thử dùng cùng cách đếm để gợi ý tiếng tiếp theo và khôi phục dấu tiếng Việt.

[Mở notebook TH03](TH03_Mo_hinh_ngon_ngu_N_gram.ipynb) · [Xem kho 144 câu](../du-lieu/th03/kho_cau.csv) · [Về trang chính](../README.md)

## Cách chạy

1. Mở notebook bằng Jupyter hoặc Google Colab. Dùng Python 3 với NumPy, pandas và Matplotlib. Không cần GPU hay truy cập mạng để lấy dữ liệu.
2. Chạy từ Phần 0 theo thứ tự. Phần 1 dùng bốn câu trong giáo trình. Từ Phần 2, chương trình đọc cột `cau` trong tệp CSV UTF-8. Nếu chỉ có notebook, chương trình dùng bản sao kèm theo.
3. Giữ nguyên thứ tự 144 câu và `SEED = 42` khi đối chiếu kết quả. Với một kho khác, thử lại từ Phần 2 và kiểm tra phần giao giữa ba tập trước khi báo cáo.

## Đối chiếu với giáo trình

Số trang trong bảng là số in trên trang giáo trình bản QĐ152 v3. Cột cuối gợi ý cách tự kiểm tra sau mỗi hoạt động.

| Mục và trang | Phần trong TH03 | Hoạt động và kết quả cần đối chiếu | Tự làm |
|---|---|---|---|
| 3.3.2–3.3.4, tr. 88–92 | 1 | Cây bigram có 5 câu, tổng xác suất bằng 1. Nhánh “bạn học tiếng_Anh” có xác suất 1/12. | Tính lại khi đã biết từ đầu là “bạn”. |
| 3.3.5, tr. 92–94 và 3.5.2, tr. 103–104 | 2–3 | Chia thành 100, 22 và 22 câu. Khi ngưỡng tần suất bằng 2, có 113 ký hiệu để dự đoán. | Phân biệt tiếng chưa gặp với tiếng đã gặp một lần. |
| 3.4.1–3.4.4, tr. 94–98 | 1 và 4 | Câu “bạn thích tiếng_Anh” có xác suất MLE bằng 0, sau khi cộng một là 1/1408. Trên kho lớn hơn, giá trị k được chọn là 0,02. | So sánh k bằng 1 và 0,02 trên tập xác thực. |
| Bảng 3.13–3.14, tr. 96–98 | 1 | Trên hai câu xác thực, với chín lần dự đoán, PP nhỏ nhất trong hai lưới lần lượt ứng với k = 0,1 và λ = 0,5. | Bỏ câu dài hơn và tính lại từng giá trị PP. |
| 3.4.5, tr. 98–101 | 4.3 | Với d bằng 0,75, xác suất Kneser–Ney của “lập_trình” sau “thích” là 0,40. Khi lịch sử mới hoàn toàn, tổng xác suất vẫn bằng 1. | Thay d bằng 0 và 1, giải thích sự thay đổi. |
| 3.5.3–3.5.5, tr. 104–107 | 1 và 5 | Trên hai câu của Bảng 3.18, perplexity của bigram là 5,30. Với hai câu dài 2 và 6 token, perplexity riêng bằng 4 và 16 cho kết quả chung 11,31. | Chỉ ra vì sao lấy trung bình cộng hai giá trị lại sai. |
| 3.1.2, tr. 81–83 và 3.5.1, tr. 101–103 | 6.1–6.2 | Đánh giá gợi ý theo vị trí, sau đó đối chiếu “thầy giáo” và “thầy giao” trong câu thêm dấu. | Tìm một lỗi do thiếu ứng viên và một lỗi do xếp hạng. |
| Hình 3.2 và Bảng 3.17a, tr. 101–103 | 6.2 | Tính tích hai xác suất qua “giao” và “giáo”, rồi đo lỗi chèn, xóa và thay trong bản chép lời. | So sánh hai cách tính WER trong [bài tiếng Việt](../phu-luc/Ung_dung_tieng_Viet.ipynb). |
| Bảng 3.21, tr. 109 | Cuối Phần 6 | Sau “mượn thêm”, từ “truyện” có xác suất 2/3. Khi chưa gặp “xin thêm”, chương trình lùi về “thêm”. | Bổ sung “xin thêm thời gian” rồi chạy lại. |
| Câu 3.4–3.8, tr. 110 | 7–8 | Đối chiếu phép tính tay với lớp `NgramLM`. | Hoàn thành các ô `TODO` và ghi nhận xét ngay trong notebook. |

Khi đổi cách tách tiếng hoặc ngưỡng tần suất, cần ghi lại cả kích thước từ vựng và số lượt `<unk>`. Chỉ xếp hạng theo perplexity khi hai mô hình cùng dự đoán trên một cách biểu diễn của cùng tập câu.
