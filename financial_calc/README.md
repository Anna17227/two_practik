# Financial Calculator

Минимальный финансовый калькулятор на Python с тестами на `pytest`.

## Структура проекта

```text
financial_calc/
├── calculator.py
├── pyproject.toml
├── README.md
└── tests/
    └── test_calculator.py
```

## Создание проекта с нуля

```bash
mkdir financial_calc
cd financial_calc
uv init
uv add --dev pytest
mkdir tests
touch calculator.py tests/test_calculator.py
```

## Установка и запуск тестов

Перейдите в папку проекта:

```bash
cd financial_calc
```

Установите зависимости через `uv`:

```bash
uv sync --dev
```

Запустите тесты:

```bash
uv run pytest
```

Альтернативно можно запустить тесты более подробно:

```bash
uv run pytest -v
```

## Доступные функции

### `calculate_simple_interest(principal, rate, time)`

Рассчитывает простой процент по формуле:

```text
principal * rate * time / 100
```

При отрицательных аргументах вызывает:

```python
ValueError("Аргументы должны быть неотрицательными")
```

### `calculate_compound_interest(principal, rate, time, n=1)`

Рассчитывает итоговую сумму при сложном проценте по формуле:

```text
principal * (1 + rate / (100 * n)) ** (n * time)
```

`n` должно быть целым положительным числом. При некорректных аргументах вызывает `ValueError`.

### `calculate_tax(amount, tax_rate)`

Рассчитывает сумму налога по формуле:

```text
amount * tax_rate / 100
```

Если `tax_rate` не находится в диапазоне от `0` до `100`, вызывает `ValueError`.
