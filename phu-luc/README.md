# Thực hành bổ sung và tài liệu đọc thêm

[Trang chính](../README.md) · [Dữ liệu](../du-lieu/README.md) · [Đối chiếu giáo trình](../DOI-CHIEU-GIAO-TRINH.md)

## Ứng dụng tiếng Việt

Mở [bài VN](Ung_dung_tieng_Viet.ipynb) hoặc chạy `python chay/chay.py VN` từ thư mục gốc. Chạy ô chuẩn bị một lần rồi tìm mã tình huống trong notebook. Có thể chia bài thành hai buổi, mỗi buổi khoảng 45 phút. Các đầu ra mẫu được lưu kèm để đọc ngay trên GitHub.

| Mã | Mục và trang in QĐ152 v3 | Việc cần làm | Kết quả để tự kiểm tra |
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

[Bảng số liệu](../du-lieu/ung-dung/ket-qua-nghien-cuu.csv) lưu 32 giá trị từ chín công trình. Chương trình tính lại chênh lệch từ các kết quả đã công bố. Không cần tải trọng số mô hình hoặc dữ liệu gốc. Các lịch học, tài liệu, câu hỏi, điểm giả định và lượt xử lý dùng để thử mã đều tự soạn. [Mô tả dữ liệu](../du-lieu/README.md) nêu đơn vị và khóa liên kết của từng tệp.

## Kiểm chứng giáo trình

[Bài KT](Kiem_chung_NLP_v2.ipynb) giữ tên tệp in ở trang 39. Phiên bản nội dung là **QĐ152 v3**. Chạy ô chuẩn bị rồi chọn phần theo số chương hoặc dùng `python chay/chay.py KT`. Các ví dụ đi từ đầu vào không có đặc trưng, ranh giới từ, xác suất chuyển tiếp, AUC khi bằng điểm, mặt nạ nhân quả đến chọn ngưỡng chấm bài và so sánh theo cặp. Xem [mốc kiểm tra từng chương](../DOI-CHIEU-GIAO-TRINH.md).

## Bài báo và dữ liệu nghiên cứu

Các số bảng sau đây theo bài báo gốc. Trang in và số bảng trong giáo trình được ghi riêng ở bảng phía trên.

- Dinh N. V., Dang T. C., Nguyen L. T., Nguyen K. V. (2024). [Multi-Dialect Vietnamese: Task, Dataset, Baseline Models and Challenges](https://aclanthology.org/2024.emnlp-main.426/). EMNLP, 7476–7498. Bảng 7, mục hạn chế.
- Vu T., Nguyen L. T., Nguyen D. Q. (2026). [Vietnamese Automatic Speech Recognition: A Revisit](https://aclanthology.org/2026.findings-eacl.345/). Findings of EACL, 6557–6568. Bảng 2 và 6.
- Hung T. Q., Nam P. T., Luu S. T., Nguyen K. V. (2026). [ViGoEmotions: A Benchmark Dataset For Fine-grained Emotion Detection on Vietnamese Texts](https://aclanthology.org/2026.eacl-long.129/). EACL, 2805–2831. Bảng 3 và 4.
- Do T. T. và cộng sự (2026). [VIVID: A Culturally Grounded Benchmark Exposing the Figurative Language Gap in Vietnamese NLP](https://aclanthology.org/2026.lrec-1.422/). LREC, 5414–5430. Bảng 3 và mục 5.1.2.
- Nguyen T. T. và cộng sự (2026). [Bahnar–Vietnamese Parallel-Sentence Retrieval: A Low-Resource Case Study with Lexical, Neural, and Hybrid Methods](https://aclanthology.org/2026.aacl-long.59/). AACL–IJCNLP, 1260–1280. Bảng 2 và kiểm định theo cặp.
- Truong T. và cộng sự (2026). [ViKhoMT: A Vietnamese–K’Ho Neural Machine Translation Dataset and Evaluation for Community Health Communication](https://aclanthology.org/2026.lrec-1.687/). LREC, 8725–8739. Mục kết quả và Bảng 11.
- Vuong T.-H.-Y. và cộng sự (2025). [DRILL Shared Task 2025: The Challenge of Deep Retrieval in the Expansive Legal Landscape](https://aclanthology.org/2025.vlsp-1.16/). VLSP, 113–119. Bảng 4, hai phương án cơ sở.
- Nguyen T.-P., Nguyen Q.-N., Nguyen M.-T. (2026). [ViLegalLM: Language Models for Vietnamese Legal Text](https://aclanthology.org/2026.findings-acl.1801/). Findings of ACL, 36136–36150. Bảng 4, cột ALQAC-MCQ.
- Mai T. T. H., Nguyễn T. L., Trịnh T. X., Lê T. T. T. (2026). [Towards Responsible AI-Assisted Grading of Vietnamese Short Answers](https://doi.org/10.33022/ijcs.v15i6.5276). The Indonesian Journal of Computer Science, 15(6), 17/12/2026. Số liệu theo tóm tắt công bố.

## Ứng dụng do đơn vị triển khai giới thiệu

Các nguồn dưới đây dùng để xác định chức năng, đối tượng sử dụng, thời điểm giới thiệu và quy mô được công bố. Để đánh giá hiệu quả, cần thêm dữ liệu về từng yêu cầu của người dùng và kết quả xử lý. Nguồn được đối chiếu ngày 22/12/2026.

- Bình dân học vụ số Đà Nẵng (30/11/2026). [Đưa tiện ích công nghệ số đến người dân](https://binhdanhocvuso.danang.gov.vn/dua-tien-ich-cong-nghe-so-den-nguoi-dan/). Số lượt hỏi đáp ở phường Hòa Khánh tính đến ngày 25/11/2026.
- Cổng thông tin điện tử tỉnh Đắk Lắk (26/03/2026). [Sở Xây dựng chính thức vận hành hệ thống chuyển đổi giọng nói AI](https://daklak.gov.vn/widget/-/so-xay-dung-chinh-thuc-van-hanh-he-thong-chuyen-oi-giong-noi-ai). Chức năng nghe văn bản và cách xử lý từ chuyên ngành.
- Dinh D. (11/07/2026). [Automatic Processing of Sino–Nôm Texts](https://www.fit.hcmus.edu.vn/news/d/automatic-processing-of-sino-nom-texts). Khoa Công nghệ thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG TP. Hồ Chí Minh. Giới thiệu hệ thống KimHanNom.
- Học viện Công nghệ Bưu chính Viễn thông (24/09/2025). [Phát triển app ứng dụng AI để đưa tiếng Việt và văn hóa Việt ra thế giới](https://ptit.edu.vn/phat-trien-app-ung-dung-ai-de-dua-tieng-viet-va-van-hoa-viet-ra-the-gioi/). Thông tin từ nhóm phát triển VieAI về đối tượng và chức năng của ứng dụng.
- Seoul Metropolitan Government (01/09/2026). [MY SEOUL+ – Cổng thông tin dành cho cư dân nước ngoài tại Seoul](https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=465100). Thông cáo của thành phố về các ngôn ngữ chính, chức năng dịch và chatbot. Tên tiếng Việt do người biên soạn dịch.
- Trường Đại học Công Thương Thành phố Hồ Chí Minh (HUIT, 2025). [HUIT ra mắt Chatbot AI tiên phong chuyển đổi số trong công tác tuyển sinh](https://adcp.huit.edu.vn/tin-tuc-hoat-dong/huit-ra-mat-chatbot-ai-tien-phong-chuyen-doi-so-trong-cong-tac-tuyen-sinh). Thông tin về lễ ra mắt ngày 08/5/2025, nguồn tư liệu và cách tổ chức hệ thống.
