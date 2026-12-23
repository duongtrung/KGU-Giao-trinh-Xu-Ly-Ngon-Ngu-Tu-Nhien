# Tra tên tệp thực hành

Tên của sáu notebook theo chương và hai notebook bổ sung được giữ nguyên. Tất cả đều đã cập nhật theo **QĐ152 v3**. Riêng bài KT giữ tên `Kiem_chung_NLP_v2.ipynb` để khớp với tên tệp ở trang 39 của sách. Dòng đầu mỗi bài ghi phiên bản nội dung. Chọn tên tệp để mở bài, chọn số chương để xem hướng dẫn hoặc dùng mã bài khi chạy bằng dòng lệnh.

[Đối chiếu mục và trang giáo trình](DOI-CHIEU-GIAO-TRINH.md) · [Chương trình chạy bài](chay/chay.py) · [Kiểm tra môi trường và dữ liệu](chay/kiem_tra.py)

## Sáu bài thực hành

| Notebook trong bản v3 | Hướng dẫn | Mã bài | Dữ liệu |
|---|---|---|---|
| [TH01_Phan_tich_quy_trinh_bai_toan_NLP.ipynb](chuong-01-tong-quan/TH01_Phan_tich_quy_trinh_bai_toan_NLP.ipynb) | [Chương 1](chuong-01-tong-quan/README.md) | `TH01` | [Bình luận và tin thư viện](du-lieu/th01/) |
| [TH02_Tien_xu_ly_va_vec_to_hoa_van_ban.ipynb](chuong-02-tien-xu-ly/TH02_Tien_xu_ly_va_vec_to_hoa_van_ban.ipynb) | [Chương 2](chuong-02-tien-xu-ly/README.md) | `TH02` | [Văn bản và truy vấn](du-lieu/th02/) |
| [TH03_Mo_hinh_ngon_ngu_N_gram.ipynb](chuong-03-mo-hinh-ngon-ngu/TH03_Mo_hinh_ngon_ngu_N_gram.ipynb) | [Chương 3](chuong-03-mo-hinh-ngon-ngu/README.md) | `TH03` | [Kho 144 câu](du-lieu/th03/kho_cau.csv) |
| [TH04_Phan_lop_van_ban_tieng_Viet.ipynb](chuong-04-phan-lop/TH04_Phan_lop_van_ban_tieng_Viet.ipynb) | [Chương 4](chuong-04-phan-lop/README.md) | `TH04` | [Phản hồi chưa chia tập](du-lieu/th04/phan_hoi.csv) |
| [TH05_Embedding_Transformer_LLM.ipynb](chuong-05-embedding-transformer/TH05_Embedding_Transformer_LLM.ipynb) | [Chương 5](chuong-05-embedding-transformer/README.md) | `TH05` | [Cặp câu, văn bản, truy vấn và phản hồi](du-lieu/th05/) |
| [TH06_Ung_dung_NLP.ipynb](chuong-06-ung-dung/TH06_Ung_dung_NLP.ipynb) | [Chương 6](chuong-06-ung-dung/README.md) | `TH06` | [Dữ liệu cho ba hướng đồ án](du-lieu/th06/) |

Để dùng JupyterLab, cài [requirements.txt](requirements.txt). Để chạy theo lô, chỉ cần [requirements-notebook.txt](requirements-notebook.txt). Để tìm lại ví dụ theo số bảng trong sách, mở [bảng đối chiếu](DOI-CHIEU-GIAO-TRINH.md) rồi dùng chức năng tìm kiếm của trình duyệt.

## Hai bài bổ sung

| Notebook | Mã bài | Khi nào dùng |
|---|---|---|
| [Ung_dung_tieng_Viet.ipynb](phu-luc/Ung_dung_tieng_Viet.ipynb) | `VN` | So sánh [số liệu từ chín nghiên cứu](du-lieu/ung-dung/ket-qua-nghien-cuu.csv), thử nhận dạng lỗi và tra cứu [sáu thông báo](du-lieu/ung-dung/thong-bao.csv) bằng [bảy câu hỏi](du-lieu/ung-dung/cau-hoi.csv). |
| [Kiem_chung_NLP_v2.ipynb](phu-luc/Kiem_chung_NLP_v2.ipynb) | `KT` | Kiểm tra từng phép tính của sáu chương bằng ví dụ nhỏ đã có sẵn trong notebook. |

Sau khi cài môi trường, có thể chạy một nhóm bài từ thư mục gốc. Chẳng hạn, lệnh dưới đây chạy TH03, TH04 và bài kiểm chứng trong cùng một lần, mỗi bài có nhật ký riêng.

```bash
python chay/chay.py TH03 TH04 KT
```

## Phân biệt các tệp dễ nhầm

| Tên cần tìm | Dùng đúng tệp theo bài |
|---|---|
| `phan_hoi.csv` | [TH04](du-lieu/th04/phan_hoi.csv) chia 125 câu khi chạy, được 74/19/32. [TH05](du-lieu/th05/phan_hoi.csv) có sẵn 75/12/38. [TH06](du-lieu/th06/phan_hoi.csv) có sẵn 75/25/25. Thứ tự là huấn luyện, xác thực, kiểm tra. |
| `truy_van.csv` | [TH02](du-lieu/th02/truy_van.csv) dùng 12 truy vấn và cột `ma_lien_quan`. [TH05](du-lieu/th05/truy_van.csv) dùng 10 truy vấn và cột `dich`. [TH06](du-lieu/th06/truy_van.csv) dùng 16 truy vấn và cột `lien_quan`. |
| `binh_luan.csv` | [TH01](du-lieu/th01/binh_luan.csv) gồm 80 bình luận có nhãn cảm xúc. [TH06](du-lieu/th06/binh_luan.csv) gồm 50 đánh giá có mã người xem, mã phim và số sao, dùng với [phim.csv](du-lieu/th06/phim.csv). |
| `tin_thu_vien.csv` và `thu_vien.csv` | [tin_thu_vien.csv](du-lieu/th01/tin_thu_vien.csv) chứa năm tin đầu vào. Khi chạy, TH01 tạo `ket_qua_TH01/thu_vien.csv` để TH04 đọc lại. Nếu chạy riêng TH04, notebook dùng năm tin có sẵn. |
| `cau_hoi.csv` và `cau-hoi.csv` | Tệp dùng **gạch dưới** ở [TH06, Phần 3A](du-lieu/th06/cau_hoi.csv) chứa bốn đáp án để đối chiếu với [tra_loi.csv](du-lieu/th06/tra_loi.csv). Tệp dùng **gạch nối** ở [phụ lục VN](du-lieu/ung-dung/cau-hoi.csv) chứa các câu tra cứu theo năm. |
| `hoi_dap.csv` và `tra_loi.csv` | [hoi_dap.csv](du-lieu/th06/hoi_dap.csv) là kho 20 mục để tìm kiếm ở Phần 3B. [tra_loi.csv](du-lieu/th06/tra_loi.csv) là 48 bài làm để chấm ở Phần 3A. Muốn xem bài B21, lọc cột `ma_bai` trong tệp này. |

Nếu muốn đổi dữ liệu, hãy lưu một bản sao và giữ nguyên tên các cột mà notebook sử dụng. Khi thấy kết quả khác giáo trình, trước tiên hãy kiểm tra đường dẫn được in ra ở ô nạp dữ liệu, cách chia tập và tên mô hình đang chạy.
