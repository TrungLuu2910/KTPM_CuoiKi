from decimal import Decimal as D
import pytest
from src.nghiep_vu import *

P = "secret_sauce"

@pytest.mark.parametrize("u,p,expected", [
    ("", P, ERR_USER),                          # đường 1
    ("standard_user", "", ERR_PASS),            # đường 2
    ("invalid_user", P, ERR_MATCH),             # đường 3
    ("standard_user", "wrong_pass", ERR_MATCH), # đường 4
    ("locked_out_user", P, ERR_LOCKED),         # đường 5
    ("standard_user", P, "OK"),                 # đường 6
    ("", "", ERR_USER),
    ("problem_user", P, "OK"),
    ("performance_glitch_user", P, "OK"),
    ("STANDARD_USER", P, ERR_MATCH),
    (" standard_user ", P, ERR_MATCH),
    ("standard_user", "SECRET_SAUCE", ERR_MATCH),
    ("a" * 256, P, ERR_MATCH),
])
def test_validate_login(u, p, expected):
    assert validate_login(u, p) == expected

@pytest.mark.parametrize("f,l,z,expected", [
    ("", "Nguyen", "700000", "Error: First Name is required"),   # đường 1
    ("An", "", "700000", "Error: Last Name is required"),        # đường 2
    ("An", "Nguyen", "", "Error: Postal Code is required"),      # đường 3
    ("An", "Nguyen", "700000", "OK"),                            # đường 4
    ("", "", "", "Error: First Name is required"),
    ("   ", "Nguyen", "700000", "Error: First Name is required"),
    ("Văn An", "Nguyễn", "SW1A 1AA", "OK"),
    ("A", "N", "1", "OK"),
])
def test_validate_checkout_info(f, l, z, expected):
    assert validate_checkout_info(f, l, z) == expected

@pytest.mark.parametrize("prices,message", [
    ([], "Cart is empty"),                 # đường 1
    ([-1], "Invalid price"),               # đường 2
    ([29.99, 0], "Invalid price"),         # đường 4
])
def test_calculate_order_total_loi(prices, message):
    with pytest.raises(ValueError, match=message):
        calculate_order_total(prices)

@pytest.mark.parametrize("prices,item,tax,total", [
    ([29.99], "29.99", "2.40", "32.39"),                       # đường 3
    ([29.99, 9.99], "39.98", "3.20", "43.18"),
    ([7.99], "7.99", "0.64", "8.63"),
    ([49.99], "49.99", "4.00", "53.99"),
    ([29.99, 9.99, 15.99, 49.99, 7.99, 15.99], "129.94", "10.40", "140.34"),
])
def test_calculate_order_total(prices, item, tax, total):
    assert calculate_order_total(prices) == (D(item), D(tax), D(total))
