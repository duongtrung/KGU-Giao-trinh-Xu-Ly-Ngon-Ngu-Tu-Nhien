# Dữ liệu thực hành

[Trang chính](../README.md) · [Cài đặt](../CAI-DAT.md) · [Nguồn công bố](../phu-luc/README.md)

Thư mục này có 24 tệp CSV, mã hóa UTF-8, dùng dấu phẩy để phân cách cột và dấu ngoặc kép để bao văn bản chứa dấu phẩy. Mỗi tệp bắt đầu bằng hàng tên cột. Dữ liệu trong sáu thư mục chương và các tình huống giả định trong bài VN là ví dụ tự soạn để học cách xử lý văn bản. Tên người, nhận xét, thời hạn và quy định trong các ví dụ chỉ dùng cho bài thực hành. Riêng bảng kết quả nghiên cứu ghi lại số liệu đã công bố và địa chỉ nguồn.

## Đọc và kiểm tra một truy vấn

Chạy từ thư mục gốc của kho. Mã dưới đây lấy các văn bản được gán là phù hợp với truy vấn đầu tiên của TH02. Có thể dùng kết quả để kiểm tra thủ công trước khi xếp hạng.

```python
from pathlib import Path
import pandas as pd

thu_muc = Path("du-lieu/th02")
kho = pd.read_csv(thu_muc / "van_ban.csv", encoding="utf-8").set_index("id")
hoi = pd.read_csv(thu_muc / "truy_van.csv", encoding="utf-8")
q = hoi.iloc[0]
ma = q["ma_lien_quan"].split("|")
assert kho.index.is_unique and set(ma) <= set(kho.index)
print(q["truy_van"])
print(kho.loc[ma, "van_ban"].to_string())
```

Với dữ liệu gốc, truy vấn “lịch thi tốt nghiệp” có hai mã liên quan là GD1 và GD5. Nếu chỉ trả về một văn bản và đó là GD5, lần tìm này có Hit@1 bằng 1 và Recall@1 bằng 1/2. Cột đáp án chỉ dùng khi chấm, không đưa vào văn bản để lập chỉ mục.

## Các tệp và khóa liên kết

| Bài và tệp | Số dòng | Ý nghĩa và quy ước |
|---|---:|---|
| TH01 · [binh_luan.csv](th01/binh_luan.csv) | 80 | `van_ban` là bình luận. `nhan` nhận giá trị tích cực hoặc tiêu cực. |
| TH01 · [tin_thu_vien.csv](th01/tin_thu_vien.csv) | 5 | `ma` xác định tin. `tin` là lời nhắn. `can_chuyen = 1` nếu cần chuyển cho thủ thư để gia hạn. TH04 dùng lại ví dụ này. |
| TH02 · [van_ban.csv](th02/van_ban.csv) | 24 | `id` duy nhất, `chu_de` và `van_ban`. Giữ dạng NFD ở DL2, NN1, SP4 khi luyện chuẩn hóa Unicode. |
| TH02 · [truy_van.csv](th02/truy_van.csv) | 12 | `truy_van` là câu hỏi. Tách `ma_lien_quan` theo dấu gạch đứng để lấy các giá trị `id`. |
| TH03 · [kho_cau.csv](th03/kho_cau.csv) | 144 | Một câu mỗi dòng ở cột `cau`. Chia 100, 22 và 22 câu theo mã trong TH03. Kho bốn câu ở đầu bài nằm trong notebook. |
| TH04 · [phan_hoi.csv](th04/phan_hoi.csv) | 125 | `sentence` là ý kiến, `sentiment` là nhãn. Chia tập trong notebook. |
| TH05 · [phan_hoi.csv](th05/phan_hoi.csv) | 125 | Thêm mã `ma` và tên tập `tap`. Chọn prompt trên tập xác thực. |
| TH05 · [cap_cau.csv](th05/cap_cau.csv) | 16 | `cau_a`, `cau_b`, `cung_nghia`. Tám cặp có nhãn 1 và tám cặp có nhãn 0. |
| TH05 · [kho_van_ban.csv](th05/kho_van_ban.csv) | 24 | `ma` xác định văn bản, `van_ban` là phần dùng để tìm. |
| TH05 · [truy_van.csv](th05/truy_van.csv) | 10 | Mỗi `truy_van` có một `dich` trỏ đến `ma` trong kho TH05. |
| TH06 · [phan_hoi.csv](th06/phan_hoi.csv) | 125 | `ma`, `sentence`, `sentiment` và `tap`. Giữ đúng tập chia riêng của TH06. |
| TH06 · [cau_hoi.csv](th06/cau_hoi.csv) | 4 | `ma` nối `cau_hoi` với `dap_an`. Học IDF chỉ trên bốn đáp án mẫu trong ví dụ này. |
| TH06 · [tra_loi.csv](th06/tra_loi.csv) | 48 | `ma_bai` nhận diện bài, `ma` trỏ đến câu hỏi. `tra_loi` là nội dung, `nhan` bằng 1 nếu đạt, 0 nếu chưa đạt. `tap` tách 24 bài xác thực và 24 bài kiểm tra. |
| TH06 · [hoi_dap.csv](th06/hoi_dap.csv) | 20 | Mã `ma` từ F01 đến F20, cùng `tieu_de` và `noi_dung`. |
| TH06 · [truy_van.csv](th06/truy_van.csv) | 16 | `truy_van` là câu hỏi. `lien_quan` chứa các mã của kho hỏi đáp, phân cách bằng dấu gạch đứng. |
| TH06 · [phim.csv](th06/phim.csv) | 24 | `ma` là khóa của phim giả định. `ten`, `the_loai` và `mo_ta` mô tả phim. |
| TH06 · [binh_luan.csv](th06/binh_luan.csv) | 50 | `nguoi_dung` và `ma` tạo thành khóa của đánh giá. Dùng `so_sao` để chọn phim cần giấu, giữ `binh_luan` của phim đó ngoài hồ sơ đang xét. |
| VN · [ket-qua-nghien-cuu.csv](ung-dung/ket-qua-nghien-cuu.csv) | 32 | Điểm của chín công trình, kèm tên mô hình, điều kiện, độ đo và địa chỉ nguồn. Các cột `muc_v3`, `bang_v3`, `trang_v3` dẫn về sách. Ô số bảng để trống khi sách nêu kết quả trong văn bản. |
| VN02 · [lich-hoc.csv](ung-dung/lich-hoc.csv) | 8 | Mỗi cặp `ma` và `truong` ứng với một trường trong lịch chuẩn và hai bản tiếng Việt, tiếng Hàn. Hai lịch học đều giả định. |
| VN06 · [tim-va-doc.csv](ung-dung/tim-va-doc.csv) | 10 | `can_cu` là tài liệu đích, `lay_duoc` là tài liệu tìm thấy. Cột `tra_loi_dung` xét riêng câu trả lời. H10 có đáp án đúng nhưng sai căn cứ. |
| VN08 · [diem-bai-lam.csv](ung-dung/diem-bai-lam.csv) | 4 | Bảng 6.10a. Điểm giảng viên và điểm của hai chương trình giả định A và B trên thang 10. |
| VN10 · [yeu-cau.csv](ung-dung/yeu-cau.csv) | 3 | Tổng hợp 100 yêu cầu giả định theo `so_luot`. Giá trị `dung` để trống khi chưa biết kết quả xử lý sau chuyển tiếp. |
| VN · [thong-bao.csv](ung-dung/thong-bao.csv) | 6 | `ma` xác định thông báo, `nam` là năm áp dụng, `loai` mô tả chủ đề và `noi_dung` là văn bản giả định. |
| VN · [cau-hoi.csv](ung-dung/cau-hoi.csv) | 7 | `id` xác định lượt hỏi, `nam` do người hỏi chọn, `cau` là truy vấn. `ma_dung` trỏ đến thông báo. THIEU nghĩa là kho chưa có căn cứ. |

## Đọc cột giá trị trong bài VN

Giữ nguyên đơn vị trước khi lấy hiệu. ViMD và PhoASR ghi WER theo phần trăm. Truy hồi Ba Na – Việt cũng ghi tỉ lệ theo phần trăm, còn DRiLL ghi recall dưới dạng tỉ số từ 0 đến 1. ViGoEmotions và ViLegalLM dùng macro-F1 trên thang 100. ViKhoMT ghi điểm BLEU. VIVID dùng thang 0–5. Trong nghiên cứu của Mai và cộng sự, MAE tính theo điểm, kappa có trọng số bậc hai là một hệ số. Xem [vị trí và nguồn](../phu-luc/README.md) trước khi so sánh.

## Cùng 125 phản hồi, ba cách dùng

Trong ba bài, nhãn 0, 1, 2 lần lượt là tiêu cực, trung tính và tích cực. Các cột dưới đây ghi số câu khi chạy cấu hình gốc. Dùng các số này để kiểm tra tập dữ liệu trước khi so sánh điểm. Không gộp ba tệp để tăng số quan sát.

| Bài | Huấn luyện | Xác thực | Kiểm tra | Mục đích |
|---|---:|---:|---:|---|
| TH04 | 74 | 19 | 32 | Tập chia có phân tầng được tạo bằng mã. |
| TH05 | 75 | 12 | 38 | Thử prompt trên 12 câu. Phép so sánh cuối dùng tối đa 10 câu mỗi lớp, thu được 28 câu từ 38 câu kiểm tra. |
| TH06 | 75 | 25 | 25 | Thử các phương án và xác định ngưỡng đọc lại. |

## Thay dữ liệu và đối chiếu kết quả

- Hãy giữ một bản gốc. Khi thêm ví dụ, dùng mã mới và cập nhật cả tệp truy vấn nếu cần. Một số phép kiểm tra trong notebook được viết cho kích thước và kết quả của kho ban đầu.
- Khi chạy riêng một notebook, kiểm tra nguồn đọc được in ra. Sửa tệp CSV trên máy sẽ không thay đổi bản nhúng ở một phiên Colab khác. Bài KT giữ riêng các ví dụ kiểm chứng để làm mốc so sánh với bài đã sửa.
- Nếu thử [UIT-VSFC](https://huggingface.co/datasets/uitnlp/vietnamese_students_feedback), đọc điều kiện sử dụng tại nguồn và giữ cách chia do nhóm công bố cung cấp. Các tệp 125 dòng đi kèm là dữ liệu tự soạn. Kho này không phân phối lại bộ UIT-VSFC hay trọng số mô hình.
- [Bảng kết quả của chín nghiên cứu](../phu-luc/README.md) cho phép tính lại chênh lệch điểm đã công bố. Bảng này không chứa bản ghi âm, văn bản gốc của người dùng hoặc đầu ra cho từng mẫu. Không dùng các số trung bình này để kiểm định theo cặp.
