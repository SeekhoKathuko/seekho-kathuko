# Python Lesson 2: Variables, Data Types and Input
# Section: Real-time scenario 1: Monthly salary slip for an HR assistant
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

HRA_PERCENT = 40          # example rate for practice
PF_PERCENT = 12           # example rate for practice
PROFESSIONAL_TAX = 200    # example amount for practice
basic, special, tds = 32500, 8750, 2140

hra = basic * HRA_PERCENT / 100
gross = basic + hra + special
pf = basic * PF_PERCENT / 100
deductions = pf + PROFESSIONAL_TAX + tds
net_pay = gross - deductions

print(f"Employee: Rahul Deshmukh (ID {1047:05d})")
print(f"{'Gross earnings':<20}{gross:>14,.2f}")
print(f"{'Total deductions':<20}{deductions:>14,.2f}")
print(f"{'NET PAY':<20}{net_pay:>14,.2f}")
print(f"Deductions are {deductions / gross:.1%} of gross.")
