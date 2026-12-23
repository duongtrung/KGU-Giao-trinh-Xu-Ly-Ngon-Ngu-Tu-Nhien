"""Kiểm tra thành phần cơ bản của kho. Không tải mô hình hoặc cài thư viện."""
import ast
import csv
import importlib.metadata as md
import json
import sys
from io import StringIO
from pathlib import Path
from chay import GOC, BAI, vi_tri

def xem_du_lieu(loi):
    """Kiểm tra tệp bắt buộc và mã nối giữa các bảng của học phần."""
    goc = GOC / "du-lieu"
    ds = {
        "th01": "binh_luan tin_thu_vien", "th02": "van_ban truy_van",
        "th03": "kho_cau", "th04": "phan_hoi",
        "th05": "phan_hoi cap_cau kho_van_ban truy_van",
        "th06": "phan_hoi cau_hoi tra_loi hoi_dap truy_van phim binh_luan",
        "ung-dung": "cau-hoi thong-bao ket-qua-nghien-cuu lich-hoc tim-va-doc diem-bai-lam yeu-cau"
    }
    bang = {}
    for muc, ten in ds.items():
        for f in ten.split():
            k = f"{muc}/{f}"
            tep = goc / (k + ".csv")
            try:
                with tep.open(encoding="utf-8-sig", newline="") as src:
                    hang = list(csv.DictReader(src, strict=True))
                if not hang or any(None in h or None in h.values() for h in hang):
                    loi.append("Thiếu hàng hoặc sai số cột ở " + k)
                else:
                    bang[k] = hang
                    print(tep.relative_to(GOC), len(hang), "dòng dữ liệu")
            except (OSError, UnicodeError, csv.Error) as e:
                loi.append(f"{k} · {e}")

    # Tránh đối chiếu nhầm hai bản của cùng bài khi chuyển giữa GitHub và Colab.
    try:
        vb = json.loads(vi_tri("VN").read_text(encoding="utf-8"))
        nhung = next(
            ast.literal_eval(cau.value) for o in vb["cells"] if o["cell_type"] == "code"
            for cau in ast.parse("".join(o["source"])).body
            if isinstance(cau, ast.Assign) and isinstance(cau.targets[0], ast.Name)
            and cau.targets[0].id == "ban_nhung"
        )
        for ten, noi_dung in nhung.items():
            nhan = "ung-dung/" + Path(ten).stem
            if list(csv.DictReader(StringIO(noi_dung))) != bang.get(nhan):
                print("Lưu ý", ten, "khác bản nhúng. Cấu hình trong kho ưu tiên CSV.")
        if len(nhung) != len(ds["ung-dung"].split()):
            loi.append("Thiếu bản nhúng trong bài VN.")
        nc = bang["ung-dung/ket-qua-nghien-cuu"]
        if len(nc) != 32 or len({r["nghien_cuu"] for r in nc}) != 9:
            loi.append("Bản đối chiếu QĐ152 v3 cần 32 kết quả từ 9 công trình.")
        for r in nc:
            if not (1 <= int(r["trang_v3"]) <= 227 and r["nguon"].startswith("https://")
                    and float(r["gia_tri"]) >= 0):
                loi.append("Kiểm tra lại dòng dữ liệu " + r["nghien_cuu"])
    except (OSError, KeyError, ValueError, StopIteration, SyntaxError) as e:
        loi.append(f"Dữ liệu VN không đầy đủ hoặc sai định dạng · {e}")

    for cha, cot, con, truong in [
        ("th02/van_ban", "id", "th02/truy_van", "ma_lien_quan"),
        ("th05/kho_van_ban", "ma", "th05/truy_van", "dich"),
        ("th06/cau_hoi", "ma", "th06/tra_loi", "ma"),
        ("th06/hoi_dap", "ma", "th06/truy_van", "lien_quan"),
        ("th06/phim", "ma", "th06/binh_luan", "ma"),
        ("ung-dung/thong-bao", "ma", "ung-dung/cau-hoi", "ma_dung")
    ]:
        if cha not in bang or con not in bang:
            continue
        try:
            ma = {r[cot] for r in bang[cha]}
            if "" in ma or len(ma) != len(bang[cha]):
                loi.append(f"Mã rỗng hoặc trùng ở {cha}")
            if con == "ung-dung/cau-hoi":
                ma.add("THIEU")
            for dong, row in enumerate(bang[con], 2):
                thieu = set(row[truong].split("|")) - ma
                if thieu:
                    loi.append(f"{con} · dòng {dong} có mã không hợp lệ {thieu}")
        except KeyError as e:
            loi.append(f"Kiểm tra tên cột {e} khi nối {cha} và {con}")


def main():
    print("G27212 · QĐ152 v3 · Python", sys.version.split()[0])
    if sys.version_info[:2] != (3, 12):
        print("Môi trường đối chiếu dùng Python 3.12. Xem CAI-DAT.md nếu cần tạo lại.")
    if sys.flags.optimize:
        sys.exit("Hãy chạy Python ở chế độ bình thường để giữ các lệnh assert.")
    loi = []
    for line in (GOC / "requirements-notebook.txt").read_text(encoding="utf-8").splitlines():
        if "==" not in line:
            continue
        ten, mau = line.strip().split("==")
        try:
            v = md.version(ten)
            print(ten, v, "" if v == mau else "(bản dùng để đối chiếu " + mau + ")")
        except md.PackageNotFoundError:
            loi.append(f"Thiếu thư viện {ten}")
    for bai in BAI:
        try:
            tep = vi_tri(bai)
            nb = json.loads(tep.read_text(encoding="utf-8"))
            if nb["nbformat"] != 4:
                raise ValueError("Cần notebook phiên bản 4.")
            if not any("QĐ152 v3" in "".join(o["source"]) for o in nb["cells"]):
                loi.append(f"Kiểm tra phiên bản giáo trình trong {tep.name}")
            dem = 0
            for i, o in enumerate(nb["cells"], 1):
                if o["cell_type"] == "code":
                    ast.parse("".join(o["source"]), filename=f"{bai} · ô {i}")
                    dem += 1
            if dem < 1:
                loi.append(f"Thiếu mã trong {bai}")
            print(bai, dem, "ô Python")
        except Exception as e:
            loi.append(f"{bai} · {e}")
    xem_du_lieu(loi)
    if loi:
        sys.exit("\n".join(loi))
    print("Đã kiểm tra thư viện, cú pháp và cấu trúc dữ liệu. Dùng chay.py để chạy thử.")

if __name__ == "__main__":
    main()
