# Python Lesson 2: Variables, Data Types and Input
# Section: Example 12: Exact paise with Decimal
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

from decimal import Decimal, ROUND_HALF_UP
print(Decimal("0.1") + Decimal("0.2"))
print(Decimal(0.1))
paisa = Decimal("0.01")
print(Decimal("2.675").quantize(paisa, rounding=ROUND_HALF_UP))
amount = Decimal("1249.99")
tax = (amount * Decimal("0.18")).quantize(paisa, rounding=ROUND_HALF_UP)
print(f"Tax: Rs {tax} | Total: Rs {amount + tax:,.2f}")
