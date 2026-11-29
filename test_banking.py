import pytest
from banking import (
    calculate_simple_interest,
    calculate_compound_amount,
    apply_transaction_fee,
    calculate_overdraft_penalty,
    convert_currency,
    is_eligible_for_loan,
    calculate_monthly_emi,
    calculate_cashback,
    validate_pin_format,
    net_account_balance,
    calculate_tax_withholding,
    split_bill_equally,
)


def test_simple_interest():
    assert calculate_simple_interest(1000, 5, 2) == 100.0


def test_compound_amount():
    assert round(calculate_compound_amount(1000, 10, 2), 2) == 1210.0


def test_transaction_fee():
    assert apply_transaction_fee(200, 5) == 190.0


def test_overdraft_penalty():
    assert calculate_overdraft_penalty(-500, 0.1) == 50.0
    assert calculate_overdraft_penalty(500, 0.1) == 0.0


def test_convert_currency():
    assert convert_currency(100, 83.5) == 8350.0


def test_loan_eligibility():
    assert is_eligible_for_loan(750, 20000) is False
    assert is_eligible_for_loan(750, 45000) is True


def test_monthly_emi():
    assert calculate_monthly_emi(12000, 12) == 1000.0


def test_cashback_cap():
    assert calculate_cashback(5000, 0.05, 100) == 100.0


def test_pin_format():
    assert validate_pin_format("1234") is True
    assert validate_pin_format("123456") is False


def test_net_account_balance():
    assert net_account_balance([1000, 500], [300, 200]) == 1000


def test_tax_withholding():
    assert calculate_tax_withholding(1000, 15) == 150.0


def test_split_bill():
    assert split_bill_equally(300, 3) == 100.0
