def _validate_non_negative(*values):
    """Проверяет, что все переданные значения неотрицательные."""
    if any(value < 0 for value in values):
        raise ValueError("Аргументы должны быть неотрицательными")


def calculate_simple_interest(principal, rate, time):
    """
    Рассчитывает простой процент.

    Формула: principal * rate * time / 100
    """
    _validate_non_negative(principal, rate, time)
    return float(principal * rate * time / 100)


def calculate_compound_interest(principal, rate, time, n=1):
    """
    Рассчитывает итоговую сумму при сложном проценте.

    Формула: principal * (1 + rate / (100 * n)) ** (n * time)
    """
    _validate_non_negative(principal, rate, time)

    if not isinstance(n, int) or n <= 0:
        raise ValueError("n должно быть целым положительным числом")

    return float(principal * (1 + rate / (100 * n)) ** (n * time))


def calculate_tax(amount, tax_rate):
    """
    Рассчитывает сумму налога.

    Формула: amount * tax_rate / 100
    """
    _validate_non_negative(amount, tax_rate)

    if not 0 <= tax_rate <= 100:
        raise ValueError("tax_rate должен быть между 0 и 100")

    return float(amount * tax_rate / 100)
