import pytest

from calculator import (
    calculate_compound_interest,
    calculate_simple_interest,
    calculate_tax,
)


class TestCalculateSimpleInterest:
    def test_calculates_simple_interest(self):
        assert calculate_simple_interest(1000, 5, 2) == 100.0
        assert calculate_simple_interest(2500, 4, 3) == 300.0

    def test_returns_zero_with_zero_values(self):
        assert calculate_simple_interest(0, 5, 2) == 0.0
        assert calculate_simple_interest(1000, 0, 2) == 0.0
        assert calculate_simple_interest(1000, 5, 0) == 0.0

    @pytest.mark.parametrize(
        "principal, rate, time",
        [
            (-1000, 5, 2),
            (1000, -5, 2),
            (1000, 5, -2),
        ],
    )
    def test_raises_value_error_for_negative_values(self, principal, rate, time):
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_simple_interest(principal, rate, time)


class TestCalculateCompoundInterest:
    def test_calculates_compound_interest(self):
        assert calculate_compound_interest(1000, 10, 2) == pytest.approx(1210.0)
        assert calculate_compound_interest(2000, 5, 3, n=4) == pytest.approx(
            2000 * (1 + 5 / (100 * 4)) ** (4 * 3)
        )

    def test_returns_zero_with_zero_values(self):
        assert calculate_compound_interest(0, 10, 2) == 0.0
        assert calculate_compound_interest(1000, 0, 2) == 1000.0
        assert calculate_compound_interest(1000, 10, 0) == 1000.0

    @pytest.mark.parametrize(
        "principal, rate, time",
        [
            (-1000, 10, 2),
            (1000, -10, 2),
            (1000, 10, -2),
        ],
    )
    def test_raises_value_error_for_negative_values(self, principal, rate, time):
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_compound_interest(principal, rate, time)

    @pytest.mark.parametrize("n", [0, -1, 1.5, "4"])
    def test_raises_value_error_for_invalid_n(self, n):
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, 10, 2, n=n)


class TestCalculateTax:
    def test_calculates_tax(self):
        assert calculate_tax(1000, 20) == 200.0
        assert calculate_tax(2500, 7.5) == 187.5

    def test_returns_zero_with_zero_values(self):
        assert calculate_tax(0, 20) == 0.0
        assert calculate_tax(1000, 0) == 0.0

    @pytest.mark.parametrize(
        "amount, tax_rate",
        [
            (-1000, 20),
            (1000, -20),
        ],
    )
    def test_raises_value_error_for_negative_values(self, amount, tax_rate):
        with pytest.raises(ValueError):
            calculate_tax(amount, tax_rate)

    @pytest.mark.parametrize("tax_rate", [-0.1, 100.1, 150])
    def test_raises_value_error_for_invalid_tax_rate(self, tax_rate):
        with pytest.raises(ValueError):
            calculate_tax(1000, tax_rate)
