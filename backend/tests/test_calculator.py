import pytest
from app.financial.calculator import financial_calculator


@pytest.mark.parametrize("numerator,denominator,expected", [
    (100, 10, 10),
    (0, 10, 0),
    (-100, 10, -10),
    (100, 4, 25),
])
def test_safe_divide(numerator, denominator, expected):
    assert financial_calculator.safe_divide(
        numerator, denominator
    ) == expected


def test_division_by_zero():
    with pytest.raises((ValueError, ZeroDivisionError)):
        financial_calculator.safe_divide(100, 0)


def test_revenue_growth():
    assert financial_calculator.revenue_growth(120, 100) == pytest.approx(20)


def test_negative_revenue_growth():
    assert financial_calculator.revenue_growth(80, 100) == pytest.approx(-20)


def test_net_profit_margin():
    assert financial_calculator.net_profit_margin(20, 100) == pytest.approx(20)


def test_current_ratio():
    assert financial_calculator.current_ratio(200, 100) == pytest.approx(2)


def test_debt_to_equity():
    assert financial_calculator.debt_to_equity(50, 100) == pytest.approx(0.5)


def test_operating_margin():
    assert financial_calculator.operating_margin(25, 100) == pytest.approx(25)


def test_earnings_per_share():
    assert financial_calculator.earnings_per_share(1000, 100) == pytest.approx(10)
