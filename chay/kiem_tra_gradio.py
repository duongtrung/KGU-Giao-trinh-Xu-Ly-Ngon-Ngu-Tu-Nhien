"""Chạy TH06 với dữ liệu mẫu, mở ba máy chủ cục bộ rồi gửi yêu cầu Gradio thật."""
import argparse
import contextlib
import io
import json
from kiem_tra_mo_hinh import doc_ma, cau_hinh
import os
import re
import tempfile
import unicodedata
from pathlib import Path
from urllib.request import urlopen


def nap_bai(goc, minilm=False):
    tep, = goc.glob("chuong-06-*/TH06_*.ipynb")
    from IPython.display import display
    import matplotlib.pyplot as plt

    chon = cau_hinh("TH06", mau=True)
    chon.update(TRUC_TUYEN=minilm, DUNG_MINILM=minilm)
    ns = {"__name__": "__main__", "display": display}
    for i, ma in doc_ma(tep, chon):
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(ma, f"{tep.name} · ô {i}", "exec"), ns)
        plt.close("all")
    assert (ns["thu"].st is not None) == minilm and not ns["DUNG_UIT_VSFC"]
    print("Bộ mã hóa", ns["thu"].loai, flush=True)
    return ns


def kiem_tra(ns, ung_dung):
    from gradio_client import Client

    def goi(k, ten, *ds):
        kq = khach[k].submit(*ds, api_name="/" + ten).result(timeout=60)
        if isinstance(kq, str) and k == "A":
            kq = json.loads(kq)
        return kq

    khach = {}
    try:
        for k, demo in ung_dung.items():
            assert not demo.share and demo.local_url.startswith("http://127.0.0.1:")
            with urlopen(demo.local_url, timeout=15) as trang:
                assert trang.status == 200 and b"gradio-app" in trang.read()
            khach[k] = Client(demo.local_url, verbose=False, httpx_kwargs={"timeout": 30})
        assert len({d.local_url for d in ung_dung.values()}) == 3

        cau = "Thầy dạy dễ hiểu"
        chuan = ns["phan_tich_tu_tep"](ns["ban_luu"], cau)
        assert goi("A", "cam_xuc", cau) == chuan
        assert goi("A", "cam_xuc", unicodedata.normalize("NFD", cau)) == chuan
        assert "thông báo" in goi("A", "cam_xuc", "   ")
        assert goi("A", "cam_xuc", "???") == {"nhãn": None, "cần người xem": True}
        assert goi("A", "cam_xuc", "   THẦY  DẠY DỄ HIỂU   ") == chuan
        print("A · Phản hồi, Unicode tổ hợp, khoảng trắng và dấu câu đều đúng.", flush=True)

        q = ns["cau_diem"]
        kq = goi("B", "tim_kiem", q)
        ds = ns["tim_kiem"](q, k=3)
        assert len(ds) == 3
        assert all(ns["KHO_HOI_DAP"][ma][1] in kq for ma, _, _ in ds)
        assert re.findall(r"\*\*(F[0-9]+) ·", kq) == [ma for ma, _, _ in ds]
        assert "Mời nhập" in goi("B", "tim_kiem", "")
        assert "Mời nhập" in goi("B", "tim_kiem", "???")
        print("B · Ba đoạn truy hồi khớp kho, câu trống và câu chỉ chứa dấu được xử lý.")

        p, q = ns["ds_ten"][0], ns["ds_ten"][4]
        du_doan = goi("C", "goi_y", "Phim rất hay", p, "Hơi chán", q)
        hs = {ns["ma_theo_ten"][p]: ns["diem_cam_xuc"]("Phim rất hay"),
              ns["ma_theo_ten"][q]: ns["diem_cam_xuc"]("Hơi chán")}
        top = ns["goi_y"](hs)
        assert len(top) == 3 and not set(top).intersection(hs)
        assert re.findall(r"^- \*\*(.*?)\*\*", du_doan, re.M) == [
            ns["PHIM"].ten[ns["ID"][m]] for m in top
        ]
        assert goi("C", "goi_y", "Hay", p, "", None).count("- **") == 3
        assert "Chưa đủ" in goi("C", "goi_y", "", None, "", None)
        assert "Chưa đủ" in goi("C", "goi_y", "Bình thường", p, "", None)
        assert "Hãy chọn phim" in goi("C", "goi_y", "Hay", None, "", None)
        assert "Hãy chọn phim" in goi("C", "goi_y", "   ", p, "", None)
        assert "khác nhau" in goi("C", "goi_y", "Hay", p, "Dở", p)
        assert "danh sách" in ns["giao_dien_goi_y"]("Hay", "Tên không hợp lệ", "", None)
        print("C · Đúng thứ tự gợi ý, xử lý thiếu dữ liệu, trùng phim và tên ngoài kho.")
    finally:
        for khach_hang in khach.values():
            khach_hang.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--goc", type=Path, default=Path(__file__).resolve().parents[1],
                        help="Thư mục gốc của kho thực hành.")
    parser.add_argument("--giu-mo", action="store_true", help="Giữ ba giao diện để thử trên trình duyệt.")
    parser.add_argument("--minilm", action="store_true", help="Dùng MiniLM với 125 câu tự soạn.")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Hãy chạy Python không có tùy chọn -O.")
    goc = args.goc.resolve()
    os.environ.update(KGU_NLP_ROOT=str(goc), GRADIO_ANALYTICS_ENABLED="False",
                      MPLBACKEND="Agg", TOKENIZERS_PARALLELISM="false",
                      GRADIO_SHARE="False", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
                      MKL_NUM_THREADS="1")
    if not args.minilm:
        os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    from importlib.metadata import version
    print("Gradio", version("gradio"), "· gradio-client", version("gradio-client"), flush=True)
    with tempfile.TemporaryDirectory() as thu_muc, contextlib.chdir(thu_muc):
        ns = nap_bai(goc, args.minilm)
        ung_dung = {}
        try:
            for k in "ABC":
                demo = ns["tao_demo_" + k]()
                ung_dung[k] = demo
                demo.launch(server_name="127.0.0.1", share=False, inbrowser=False,
                            prevent_thread_lock=True, quiet=True)
                print(k, demo.local_url, flush=True)
            kiem_tra(ns, ung_dung)
            print("Ba giao diện đã vượt qua kiểm tra.", flush=True)
            if args.giu_mo:
                input("Nhấn Enter để đóng ba giao diện. ")
        finally:
            for demo in ung_dung.values():
                demo.close()


if __name__ == "__main__":
    main()
