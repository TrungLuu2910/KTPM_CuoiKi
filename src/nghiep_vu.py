"""Mô phỏng logic nghiệp vụ saucedemo theo yêu cầu R01, R04 (không phải mã nguồn thật của web).
Chú thích [n] là số nút trên đồ thị luồng điều khiển (CFG)."""
from decimal import Decimal, ROUND_HALF_UP

TAI_KHOAN = ("standard_user", "problem_user", "performance_glitch_user", "locked_out_user")
MAT_KHAU = "secret_sauce"
THUE = Decimal("0.08")

ERR_USER = "Epic sadface: Username is required"
ERR_PASS = "Epic sadface: Password is required"
ERR_MATCH = "Epic sadface: Username and password do not match any user in this service"
ERR_LOCKED = "Epic sadface: Sorry, this user has been locked out."


def validate_login(username, password):
    if username == "":                      # [1]
        return ERR_USER                     # [2]
    if password == "":                      # [3]
        return ERR_PASS                     # [4]
    if username not in TAI_KHOAN:           # [5]
        return ERR_MATCH                    # [6]
    if password != MAT_KHAU:                # [7]
        return ERR_MATCH                    # [8]
    if username == "locked_out_user":       # [9]
        return ERR_LOCKED                   # [10]
    return "OK"                             # [11]


def validate_checkout_info(first_name, last_name, postal_code):
    if first_name.strip() == "":                        # [1]
        return "Error: First Name is required"          # [2]
    if last_name.strip() == "":                         # [3]
        return "Error: Last Name is required"           # [4]
    if postal_code.strip() == "":                       # [5]
        return "Error: Postal Code is required"         # [6]
    return "OK"                                         # [7]


def calculate_order_total(prices):
    if len(prices) == 0:                                # [1]
        raise ValueError("Cart is empty")               # [2]
    item_total = Decimal("0")                           # [3]
    for price in prices:                                # [4]
        value = Decimal(str(price))
        if value <= 0:                                  # [5]
            raise ValueError("Invalid price")           # [6]
        item_total += value                             # [7]
    tax = (item_total * THUE).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)   # [8]
    return item_total, tax, item_total + tax            # [8]
