"""Chạy các ô Python đã phát hành trong một thư mục kết quả riêng."""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
BAI = [f"TH{i:02}" for i in range(1, 7)] + ["VN", "KT"]

def vi_tri(ten):
    if ten in {"VN", "KT"}:
        return GOC / "phu-luc" / {"VN": "Ung_dung_tieng_Viet.ipynb",
                                  "KT": "Kiem_chung_NLP_v2.ipynb"}[ten]
    ds = list(GOC.glob(f"chuong-{ten[2:]}-*/{ten}_*.ipynb"))
    if len(ds) != 1:
        raise FileNotFoundError(f"Cần một notebook cho {ten}, tìm thấy {len(ds)}.")
    return ds[0]

def mot_bai(ten):
    from IPython.display import display
    import matplotlib.pyplot as plt
    ns = {"display": display, "__name__": "__main__"}
    dem = 0
    tep = vi_tri(ten)
    for i, o in enumerate(json.loads(tep.read_text(encoding="utf-8"))["cells"], 1):
        if o["cell_type"] != "code":
            continue
        print(f"\n--- {ten} · ô {i} ---", flush=True)
        try:
            exec(compile("".join(o["source"]), f"{tep.name} | ô {i}", "exec"), ns)
            for so in plt.get_fignums():
                hinh = Path("hinh")
                hinh.mkdir(exist_ok=True)
                plt.figure(so).savefig(hinh / f"{ten}-{i:03d}-{so}.png", dpi=155, bbox_inches="tight")
            dem += 1
        finally:
            plt.close("all")
    print(f"\nHoàn tất {ten} · {dem} ô Python.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bai", nargs="*", help="TH01 … TH06, VN, KT. Bỏ trống để chạy cả tám.")
    parser.add_argument("--mot", choices=BAI, help=argparse.SUPPRESS)
    parser.add_argument("--dich", type=Path, default=GOC / "ket-qua")
    args = parser.parse_args()
    if sys.flags.optimize:
        parser.error("Dùng Python ở chế độ bình thường để thực hiện các lệnh assert.")
    if args.mot:
        mot_bai(args.mot)
        return
    ds = list(dict.fromkeys(t.upper() for t in args.bai)) or BAI
    if set(ds) - set(BAI):
        parser.error("Tên bài hợp lệ gồm " + ", ".join(BAI))
    args.dich.mkdir(exist_ok=True, parents=True)
    phien = Path(tempfile.mkdtemp(prefix="lan-", dir=args.dich.resolve()))
    print("Thư mục kết quả", phien, flush=True)
    env = dict(os.environ, KGU_NLP_ROOT=str(GOC), PYTHONUTF8="1", PYTHONHASHSEED="42",
               MPLBACKEND="Agg", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
               OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
               TOKENIZERS_PARALLELISM="false")
    env.pop("PYTHONOPTIMIZE", None)
    code = 0
    bao_cao = []
    for ten in ds:
        f = phien / (ten + ".txt")
        with f.open("w", encoding="utf-8") as out:
            proc = subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).resolve()), "--mot", ten],
                                  cwd=phien, stdout=out, stderr=subprocess.STDOUT, env=env)
        s = f.read_text(encoding="utf-8", errors="replace").strip().splitlines()
        bao_cao.append({"bai": ten, "nhat_ky": f.name, "ma_thoat": proc.returncode,
                         "so_o": sum(t.startswith(f"--- {ten} · ô ") for t in s)})
        if proc.returncode:
            print(f"Lỗi ở {ten}. Xem {f}", file=sys.stderr)
            print("\n".join(s[-9:]), file=sys.stderr)
            code = 1
        else:
            print(s[-1], flush=True)
    tong = phien / "tong-hop.json"
    tong.write_text(json.dumps({"giao_trinh": "QĐ152 v3", "python": sys.version.split()[0],
                                 "bai": bao_cao}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Số bài hoàn tất", sum(r["ma_thoat"] == 0 for r in bao_cao), "/", len(ds))
    print("Bảng tổng hợp", tong)
    return code

if __name__ == "__main__":
    sys.exit(main())
