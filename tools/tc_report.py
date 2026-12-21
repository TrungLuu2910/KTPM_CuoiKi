"""Tong hop ket qua kiem thu tu dong theo ma TC cua TV2.

Cach dung (sau khi chay pytest voi --junitxml reports/e2e-<ten>.xml):
    python tools/tc_report.py
    python tools/tc_report.py --excel "Ho_so_kiem_thu.xlsx"   # them: ca nao chua tu dong hoa

Ket qua: reports/ket_qua_theo_TC.csv (moi dong = 1 ma TC x 1 trinh duyet)
"""
import argparse
import csv
import glob
import os
import re
import xml.etree.ElementTree as ET

THU_TU = {"FAIL": 0, "XFAIL": 1, "SKIP": 2, "PASS": 3}


def doc_junit(duong_dan):
    ten = re.sub(r"^e2e-?", "", os.path.splitext(os.path.basename(duong_dan))[0]) or "local"
    ket_qua = []
    for case in ET.parse(duong_dan).getroot().iter("testcase"):
        ma = [
            p.get("value")
            for p in case.iter("property")
            if p.get("name") == "tc"
        ]
        if not ma:
            continue
        if case.find("failure") is not None or case.find("error") is not None:
            tt = "FAIL"
        elif case.find("skipped") is not None:
            skip = case.find("skipped")
            nhan = (skip.get("type", "") + skip.get("message", "")).lower()
            tt = "XFAIL" if "xfail" in nhan else "SKIP"
        else:
            tt = "PASS"
        for chuoi in ma:
            for tc in chuoi.split(","):
                ket_qua.append((tc.strip(), case.get("name"), ten, tt))
    return ket_qua


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reports", default="reports")
    ap.add_argument("--excel", help="File Excel ho so kiem thu cua TV2 (sheet TestCase)")
    args = ap.parse_args()

    dong = []
    for f in sorted(glob.glob(os.path.join(args.reports, "e2e*.xml"))):
        dong.extend(doc_junit(f))
    if not dong:
        print("Khong co file e2e*.xml. Chay: pytest tests/e2e --junitxml reports/e2e-local.xml")
        return

    out = os.path.join(args.reports, "ket_qua_theo_TC.csv")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["ma_tc", "ca_tu_dong", "trinh_duyet", "ket_qua"])
        w.writerows(sorted(dong))

    tong = {}
    for tc, _, _, tt in dong:
        if tc not in tong or THU_TU[tt] < THU_TU[tong[tc]]:
            tong[tc] = tt
    dem = {k: list(tong.values()).count(k) for k in THU_TU}
    print(f"Da tu dong hoa {len(tong)} ma TC: " + ", ".join(f"{k}={v}" for k, v in dem.items()))
    for tc in sorted(tong):
        if tong[tc] == "FAIL":
            print("  FAIL :", tc)
    print("Da ghi:", out)

    if args.excel:
        import openpyxl

        ws = openpyxl.load_workbook(args.excel, data_only=True)["TestCase"]
        tat_ca = [r[0] for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]
        chua = [t for t in tat_ca if t not in tong]
        print(f"\nBao phu: {len(tat_ca) - len(chua)}/{len(tat_ca)} ca ({(len(tat_ca) - len(chua)) / len(tat_ca):.0%})")
        print("Chua tu dong hoa (kiem thu thu cong):", ", ".join(chua))


if __name__ == "__main__":
    main()
