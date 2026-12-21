# Kiểm thử Swag Labs (https://www.saucedemo.com)

## Cài đặt (Python 3.10 trở lên)
    python -m venv .venv
    .venv\Scripts\activate          # Windows
    source .venv/bin/activate       # macOS / Linux
    pip install -r requirements.txt
    playwright install chromium

## Chạy
    pytest tests/e2e                # toàn bộ (hồi quy)
    pytest tests/e2e -m smoke       # ca cốt lõi
    pytest tests/e2e --headed --slowmo 500   # xem trình duyệt chạy
    playwright install firefox webkit
    pytest tests/e2e --browser firefox --browser webkit   # trình duyệt khác (R06.2)

## Báo cáo theo mã TC (cho Chương 8, 9 và TV4)
    pytest tests/e2e --junitxml reports/e2e-local.xml
    python tools/tc_report.py
    python tools/tc_report.py --excel "Ho_so_kiem_thu.xlsx"   # thêm: ca nào chưa tự động hóa

- `reports/tc_map.csv`: bảng ghép mã TC của TV2 với ca tự động (sinh khi chạy pytest).
- `reports/ket_qua_theo_TC.csv`: kết quả PASS / FAIL / XFAIL theo từng mã TC và trình duyệt.
- XFAIL = lỗi đã biết của Swag Labs (ví dụ `problem_user` trùng ảnh, ID sản phẩm ngoài phạm vi vẫn hiện nút thêm giỏ), không làm CI đỏ.

## Cấu trúc
- `pages/`: Page Object
- `tests/e2e/`: kiểm thử giao diện, tên hàm bắt đầu bằng mã yêu cầu (`test_R04_2_...`),
  mỗi ca gắn mã TC bằng `@pytest.mark.tc("TC_TT_15")`
- `tests/unit/`: Unit Test (mã nguồn mô phỏng đặt trong `src/`)
- `tools/tc_report.py`: tổng hợp kết quả theo mã TC
- `.github/workflows/test.yml`: CI (Unit Test + 3 trình duyệt)

## Không tự động hóa (kiểm thử thủ công)
Ca có kỳ vọng còn là giả định chờ TV1 xác nhận (TC_DN_12–15, 21, 26; TC_TT_08, 10, 21, 22, 27, 28;
TC_MN_02), kiểm tra Edge (TC_PCN_05), mua hàng chỉ bằng bàn phím (TC_PCN_12), tương phản màu (TC_PCN_14).
