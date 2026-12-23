# Giáo trình Xử lý ngôn ngữ tự nhiên · Thực hành QĐ152 v3

**Học phần G27212** · Khoa Thông tin và Truyền thông · Trường Đại học Kiên Giang  
**Tác giả giáo trình** · TS. Dương Trung Nghĩa (Chủ biên), ThS. Nguyễn Nhựt Quỳnh

Sáu bài thực hành bám theo sáu chương của giáo trình. Hai notebook bổ sung giúp bạn thử mười tình huống ứng dụng tiếng Việt và kiểm chứng các phép tính trong sách. Kho có 24 tệp CSV. Bạn có thể chạy toàn bộ bài mặc định trên CPU sau khi cài môi trường.

**Mã thực hành v3.1 · Giáo trình v3** — [Cài mô hình và Gradio](CAI-DAT.md) · [Kết quả kiểm thử và ví dụ nhập liệu](KIEM-THU.md)

**Lần đầu mở kho** · [Cài đặt](CAI-DAT.md) → [Chạy TH01](chuong-01-tong-quan/README.md) → [Đọc kết quả theo trang sách](DOI-CHIEU-GIAO-TRINH.md)

[Chạy theo nhóm bài](chay/README.md) · [Dữ liệu](du-lieu/README.md) · [Tra tên tệp](TRA-TEN-TEP.md) · [Tài liệu đọc thêm](phu-luc/README.md)

## Bắt đầu

- **Trên máy cá nhân** — Tải ZIP, giải nén rồi mở thư mục chứa tệp này. Làm theo [hướng dẫn cho Windows, macOS và Linux](CAI-DAT.md). Sau lần cài thư viện đầu tiên, tất cả các bài đều có thể chạy với CPU và dữ liệu kèm theo.
- **Trên Google Colab** — Tải tệp `.ipynb` của chương đang học, mở [Google Colab](https://colab.research.google.com/), chọn **File → Upload notebook** và chạy từ đầu. Mỗi notebook có sẵn dữ liệu mẫu để dùng khi thiếu thư mục CSV. Lưu một bản riêng trước khi thay đổi mã.
- **Khi đọc giáo trình** — Tìm số bảng hoặc số mục trong [bảng đối chiếu](DOI-CHIEU-GIAO-TRINH.md). Chẳng hạn, với Bảng 4.20, hãy tự chọn ngưỡng, tính chi phí rồi kiểm tra bằng Phần 1.3 của TH04.

## Bài thực hành theo chương

Số trang trong cột đầu là trang in của bản v3. Để xem phần thực hành cuối chương, mở lần lượt các trang **39, 75, 107, 143, 179 và 221**. Mỗi thư mục có hướng dẫn, câu hỏi tự kiểm tra và liên kết đến dữ liệu.

Chọn tên chương để xem hướng dẫn, chọn mã bài để mở trực tiếp notebook.

| Chương | Bài | Câu hỏi thực hành |
|---|---|---|
| [1. Tổng quan về xử lý ngôn ngữ tự nhiên · tr. 1–43](chuong-01-tong-quan/README.md) | [TH01](chuong-01-tong-quan/TH01_Phan_tich_quy_trinh_bai_toan_NLP.ipynb) | Khi nào cần chuyển một bình luận cho người đọc dù mô hình vẫn trả về nhãn? |
| [2. Tiền xử lý và biểu diễn văn bản · tr. 44–79](chuong-02-tien-xu-ly/README.md) | [TH02](chuong-02-tien-xu-ly/TH02_Tien_xu_ly_va_vec_to_hoa_van_ban.ipynb) | Vì sao hai thông báo khác hạn nộp có thể có độ tương đồng bằng 1? |
| [3. Mô hình ngôn ngữ · tr. 80–111](chuong-03-mo-hinh-ngon-ngu/README.md) | [TH03](chuong-03-mo-hinh-ngon-ngu/TH03_Mo_hinh_ngon_ngu_N_gram.ipynb) | Mô hình bigram sinh câu chưa gặp bằng cách nào? Dùng Viterbi để khôi phục dấu ra sao? |
| [4. Phân lớp văn bản · tr. 112–148](chuong-04-phan-lop/README.md) | [TH04](chuong-04-phan-lop/TH04_Phan_lop_van_ban_tieng_Viet.ipynb) | Cùng một độ chính xác, vì sao hai quy tắc lại đòi hỏi số lượt đọc khác nhau? |
| [5. Biểu diễn ngữ nghĩa, Transformer và mô hình ngôn ngữ lớn · tr. 149–183](chuong-05-embedding-transformer/README.md) | [TH05](chuong-05-embedding-transformer/TH05_Embedding_Transformer_LLM.ipynb) | Mặt nạ nhân quả tác động thế nào đến attention? Làm sao chọn prompt mà vẫn giữ riêng tập kiểm tra? |
| [6. Ứng dụng xử lý ngôn ngữ tự nhiên · tr. 184–225](chuong-06-ung-dung/README.md) | [TH06](chuong-06-ung-dung/TH06_Ung_dung_NLP.ipynb) | Đo chất lượng phân lớp phản hồi, chấm câu trả lời, tìm kiếm và gợi ý phim bằng cách nào? |

## Thử một ví dụ trong sách

Từ bốn câu huấn luyện, mô hình ở Bảng 3.7 (trang 89) sinh được năm câu. Hình 3.1 (trang 92) phóng to hai nhánh bắt đầu bằng “bạn”. Ở cây đầy đủ dưới đây, lần theo nhánh “bạn học tiếng_Anh”, ta được xác suất của câu “bạn học tiếng_Anh” bằng (1/4) × 1 × (1/3) × 1 = **1/12**. Hãy cộng xác suất của cả năm lá, rồi kiểm tra lại bằng [Phần 1 của TH03](chuong-03-mo-hinh-ngon-ngu/TH03_Mo_hinh_ngon_ngu_N_gram.ipynb). Vì sao cùng câu ấy có xác suất bằng 0 với mô hình trigram chưa làm trơn?

![Cây bigram từ bốn câu huấn luyện. Năm lá có xác suất 1/6, 1/12, 1/3, 1/6 và 1/4.](phu-luc/cay-xac-suat.png)

## Bài bổ sung

| Mã | Notebook | Nội dung |
|---|---|---|
| VN | [Ứng dụng NLP tiếng Việt](phu-luc/Ung_dung_tieng_Viet.ipynb) | Làm [mười bài toán](phu-luc/README.md) từ giọng địa phương, lớp học cho người Việt ở nước ngoài, dịch K’Ho – Việt đến tìm câu Ba Na – Việt. Đối chiếu 32 số liệu từ chín công trình. |
| KT | [Kiểm chứng các ví dụ của giáo trình](phu-luc/Kiem_chung_NLP_v2.ipynb) | Kiểm tra phép tính của sáu chương. Bài đã cập nhật theo v3 và giữ tên tệp in ở trang 39 để bạn tìm được đúng bài. |

**Một câu hỏi để thử ngay**. Khi hỏi hạn nộp hồ sơ xét tuyển năm 2026 ở VN09, tìm trên toàn kho cho mã A. Sau khi lọc theo năm, kết quả thành F. Mở [sáu thông báo](du-lieu/ung-dung/thong-bao.csv) và giải thích vì sao thêm tên thủ tục mới đưa B lên đầu. Tiếp theo, đổi “nộp” thành “rút” và kiểm tra xem kho có đủ căn cứ trả lời hay chưa.

## Chạy bằng dòng lệnh

Sau khi [cài môi trường](CAI-DAT.md), dùng ba lệnh dưới đây để kiểm tra thư viện, chạy riêng TH03 và VN, rồi chạy trọn bộ nếu cần. Mỗi lần chạy tạo một thư mục kết quả mới. Lệnh thứ ba chạy lại cả hai bài của lệnh thứ hai.

```bash
python chay/kiem_tra.py
python chay/chay.py TH03 VN
python chay/chay.py
```

Bạn sẽ thấy thư mục kết quả mới, gồm nhật ký từng bài, các hình và tệp `tong-hop.json`. Khi chạy trọn bộ, dòng cuối phần kiểm tra phải báo **Số bài hoàn tất 8 / 8**. Xem [cách đọc nhật ký và hình](chay/README.md). Các số liệu trên dữ liệu tự soạn dùng để kiểm tra cách làm. Khi chạy TH05 và TH06, hãy ghi tên bộ mã hóa và nguồn dữ liệu thực sự được dùng. TH05 có chế độ mô phỏng đầu ra bằng luật, nên chỉ kết luận về năng lực mô hình ngôn ngữ khi đã chạy đúng mô hình đó.

## Mô hình và giao diện tùy chọn

Sau khi [cài các gói tùy chọn](CAI-DAT.md), hãy thử TH06 với 125 câu tự soạn. Lệnh đầu kiểm tra mô hình MiniLM. Lệnh sau mở ba giao diện để phân tích phản hồi, tìm thông tin học phần và gợi ý phim. Nhấn Enter trong cửa sổ lệnh khi muốn đóng.

```bash
python chay/kiem_tra_mo_hinh.py TH06 --mau
python chay/kiem_tra_gradio.py --minilm --giu-mo
```

Nếu chỉ cài Gradio, dùng `python chay/kiem_tra_gradio.py --giu-mo`. Xem [các lệnh kiểm tra theo bài](chay/README.md) để thử underthesea, UIT-VSFC, XLM-R và Qwen. Các lệnh này giữ nguyên nội dung notebook. Khi bật một mô hình hoặc nguồn dữ liệu, hãy xử lý lỗi tải trước khi báo cáo kết quả.

## Khi làm bài

Trước khi chạy, ghi dự đoán của mình. Giữ nguyên lần chạy đầu làm mốc, chỉ thay đổi một yếu tố rồi so sánh trên cùng tập xác thực. Chọn một trường hợp kết quả khác dự kiến, trích đầu vào và chỉ ra bước nào gây ra khác biệt. Khi đã xem lỗi trên tập kiểm tra để điều chỉnh phương án, cần có dữ liệu mới cho lần đánh giá tiếp theo.

Dữ liệu mẫu, phạm vi sử dụng và đường dẫn đến tài nguyên bên ngoài được mô tả trong [hướng dẫn dữ liệu](du-lieu/README.md). Không đưa thông tin nhận dạng sinh viên, khóa truy cập hay tệp mô hình đã huấn luyện bằng dữ liệu riêng lên kho công khai.


## Dành cho giảng viên

Dùng [bảng đối chiếu](DOI-CHIEU-GIAO-TRINH.md) để chọn phép tính trước khi lên lớp. Với bài nhóm, có thể yêu cầu nộp notebook kèm bảng ghi dữ liệu, cấu hình, kết quả ban đầu, kết quả sau một thay đổi và một trường hợp sai. [Quy trình GitHub Actions](.github/workflows/kiem-tra.yml) chạy kiểm tra và cả tám bài khi có thay đổi mã nguồn hoặc khi khởi chạy thủ công trên GitHub. Các phần dùng mô hình tải ngoài và giao diện tương tác được để tắt.
