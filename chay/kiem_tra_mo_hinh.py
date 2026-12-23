"""Chạy các nhánh tùy chọn trong tiến trình riêng, giữ nguyên tệp notebook."""
import argparse
import contextlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

from chay import GOC, vi_tri

CAC_BAI = ("TH01", "TH02", "TH04", "TH05", "TH06")


def cau_hinh(ten, mau):
    if ten in ("TH01", "TH02"):
        return {"DUNG_UNDERTHESEA": True}
    if ten == "TH04":
        return {"DUNG_DU_LIEU_MAU": False}
    chon = {"TRUC_TUYEN": True, "DUNG_UIT_VSFC": not mau, "DUNG_MINILM": True}
    if ten == "TH05":
        chon.update(CHAY_MLM=True, DUNG_QWEN=True)
    else:
        chon.update(CHAY_DEMO_A=False, CHAY_DEMO_B=False, CHAY_DEMO_C=False)
    return chon


def doc_ma(tep, chon):
    """Đổi đúng một phép gán cho mỗi cờ tại bản sao trong bộ nhớ."""
    bai = json.loads(tep.read_text(encoding="utf-8"))
    dem = dict.fromkeys(chon, 0)
    ds = []
    for i, o in enumerate(bai["cells"], 1):
        if o["cell_type"] != "code":
            continue
        ma = "".join(o["source"])
        for co, gt in chon.items():
            mau = rf"^{co}[ \t]*=[ \t]*(?:True|False|TRUC_TUYEN)(?=[ \t]*(?:#|$))"
            ma, so = re.subn(mau, f"{co} = {gt}", ma, flags=re.MULTILINE)
            dem[co] += so
        ds.append((i, ma))
    if any(n != 1 for n in dem.values()):
        raise ValueError(f"{tep.name} · Cần đúng một phép gán cho mỗi cờ. Kết quả {dem}")
    return ds


def doi_chieu(ten, ns, mau):
    if ten == "TH01":
        assert ns["CO_UNDERTHESEA"] and len(ns["so_sanh_uts"]) == 3
        return "underthesea · 3 câu so sánh"
    if ten == "TH02":
        assert ns["CO_UNDERTHESEA"] and len(ns["danh_gia_uts"]) == 5
        return "underthesea · 5 câu chấm ranh giới từ"
    if ten == "TH04":
        assert ns["NGUON"].startswith("UIT-VSFC")
        return ns["NGUON"]
    nguon = ns["NGUON" if ten == "TH05" else "NGUON_A"]
    assert nguon.startswith("UIT-VSFC") == (not mau)
    if ten == "TH05":
        assert ns["LOAI_EMB"] == ns["TEN_EMB"] and ns["LOAI_LLM"] == ns["TEN_LLM"]
        assert [len(ds) for ds in ns["ket_qua_mlm"]] == [5, 5]
        assert len(ns["kiem_tra"]) == 2 and len(ns["lay_mau_66"]) == 3
        nhat_ky = ns["NHAT_KY"]
        assert len(nhat_ky) == 6 and all(h["phiên bản"] == ns["BAN_LLM"] for h in nhat_ky)
        dung = (ns["doi_chieu_json"]["kiểm tra toàn bộ"] == "đúng").sum()
        return (f"{nguon} · MiniLM, XLM-R, Qwen · {sum(h['số câu'] for h in nhat_ky)} "
                f"lượt phân lớp · trích xuất đúng toàn bộ {dung}/3")
    assert ns["thu"].st is not None and ns["ma_hoa_A"].st is not None
    assert ns["X_train"].shape == (len(ns["train"]), 384)
    return f"{nguon} · MiniLM · ma trận huấn luyện {ns['X_train'].shape}"


def thu_mot(ten, mau):
    from IPython.display import display
    import matplotlib.pyplot as plt
    ns = {"display": display, "__name__": "__main__"}
    tep = vi_tri(ten)
    ds = doc_ma(tep, cau_hinh(ten, mau))
    bat_dau = time.monotonic()
    with open(os.devnull, "w", encoding="utf-8") as bo_qua:
        for i, ma in ds:
            print(f"{ten} · ô {i} · {time.monotonic() - bat_dau:.0f} s", flush=True)
            with contextlib.redirect_stdout(bo_qua):
                exec(compile(ma, f"{tep.name} · ô {i}", "exec"), ns)
            plt.close("all")
    print(f"Đạt {ten} · {len(ds)} ô Python · {doi_chieu(ten, ns, mau)}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bai", nargs="*", help="TH01 TH02 TH04 TH05 TH06. Bỏ trống để chạy cả năm.")
    parser.add_argument("--mau", action="store_true",
                        help="TH05 và TH06 dùng 125 câu tự soạn. TH04 luôn dùng UIT-VSFC.")
    parser.add_argument("--mot", choices=CAC_BAI, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Cần bật assert. Bỏ tùy chọn -O.")
    if args.mot:
        thu_mot(args.mot, args.mau)
        return
    ds = list(dict.fromkeys(t.upper() for t in args.bai)) or CAC_BAI
    if set(ds) - set(CAC_BAI):
        parser.error("Chọn trong " + ", ".join(CAC_BAI))
    env = dict(os.environ, KGU_NLP_ROOT=str(GOC), PYTHONUTF8="1", PYTHONHASHSEED="42",
               MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="3",
               MKL_NUM_THREADS="1", TOKENIZERS_PARALLELISM="false",
               HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_DISABLE_XET="1")
    loi = []
    with tempfile.TemporaryDirectory() as thu_muc:
        for ten in ds:
            lenh = [sys.executable, "-X", "utf8", str(Path(__file__).resolve()), "--mot", ten]
            if args.mau:
                lenh.append("--mau")
            if subprocess.run(lenh, cwd=thu_muc, env=env).returncode:
                loi.append(ten)
    print(f"Số bài hoàn tất {len(ds)-len(loi)} / {len(ds)}")
    if loi:
        sys.exit("Cần kiểm tra " + ", ".join(loi))


if __name__ == "__main__":
    main()
