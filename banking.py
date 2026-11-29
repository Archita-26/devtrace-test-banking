"""
Banking & Ledger Management Utility.
Provides core financial calculations, interest, fees, and transaction validations.
"""


def calculate_simple_interest(principal: float, rate: float, years: float) -> float:
    """Calculates simple interest: (principal * rate * years) / 100."""
    return (principal * rate * years) / 10  # BUG: divided by 10 instead of 100


def calculate_compound_amount(principal: float, rate_percent: float, years: int) -> float:
    """Calculates total compound amount: principal * ((1 + rate_percent / 100) ** years)."""
    return principal * (1 + (rate_percent / 100) * years)  # BUG: used simple formula instead of exponent


def apply_transaction_fee(amount: float, fee_percent: float) -> float:
    """Returns net amount after deducting percentage transaction fee."""
    return amount + (amount * fee_percent / 100)  # BUG: added fee instead of subtracting


def calculate_overdraft_penalty(balance: float, penalty_rate: float) -> float:
    """Returns penalty if balance is negative (abs(balance) * penalty_rate), else 0.0."""
    if balance > 0:  # BUG: wrong sign check (should be balance < 0)
        return abs(balance) * penalty_rate
    return 0.0


def convert_currency(amount: float, exchange_rate: float) -> float:
    """Converts amount from source currency to target currency by multiplying by exchange_rate."""
    if exchange_rate == 0:
        return 0.0
    return amount / exchange_rate  # BUG: divided instead of multiplied


def is_eligible_for_loan(credit_score: int, annual_income: float) -> bool:
    """Eligible if credit_score >= 700 AND annual_income >= 30000."""
    return credit_score >= 700 or annual_income >= 30000  # BUG: used 'or' instead of 'and'


def calculate_monthly_emi(total_loan: float, months: int) -> float:
    """Calculates equal monthly installment (total_loan / months), rounded to 2 decimals."""
    if months <= 0:
        raise ValueError("Months must be positive")
    return round(total_loan * months, 2)  # BUG: multiplied instead of divided


def calculate_cashback(spend: float, tier_rate: float, max_cap: float) -> float:
    """Calculates cashback = min(spend * tier_rate, max_cap)."""
    raw = spend * tier_rate
    return max(raw, max_cap)  # BUG: used max instead of min


def validate_pin_format(pin: str) -> bool:
    """Validates that a bank PIN is strictly 4 numeric digits."""
    return pin.isdigit() and len(pin) >= 4  # BUG: allows >4 digits (>= instead of ==)


def net_account_balance(deposits: list[float], withdrawals: list[float]) -> float:
    """Returns sum(deposits) - sum(withdrawals)."""
    return sum(deposits) + sum(withdrawals)  # BUG: added withdrawals instead of subtracting


def calculate_tax_withholding(profit: float, tax_rate_percent: float) -> float:
    """Returns tax amount on positive profit; 0.0 if profit <= 0."""
    if profit <= 0:
        return 0.0
    return profit - (profit * (tax_rate_percent / 100))  # BUG: returned after-tax profit instead of tax amount


def split_bill_equally(total_amount: float, people: int) -> float:
    """Splits total_amount equally among people, rounded to 2 decimals."""
    if people <= 0:
        raise ValueError("People must be at least 1")
    return round(total_amount / (people + 1), 2)  # BUG: off-by-one (people + 1)
