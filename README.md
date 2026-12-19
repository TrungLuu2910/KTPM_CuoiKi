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
    pytest tests/e2e --browser firefox --browser webkit   # trình duyệt khác (R06.2)
    playwright install firefox webkit                    # cài thêm trình duyệt
    pytest tests/e2e --headed --slowmo 500   # xem trình duyệt chạy

## Cấu trúc
- `pages/`: Page Object
- `tests/e2e/`: kiểm thử giao diện
- `tests/unit/`: Unit Test (mã nguồn mô phỏng đặt trong `src/`)
- `.github/workflows/test.yml`: CI

## Quy ước
Tên hàm kiểm thử bắt đầu bằng mã yêu cầu (ví dụ `test_R04_2_...`) để đối chiếu với ma trận RTM.
