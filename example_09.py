# Python Lesson 2: Variables, Data Types and Input
# Section: Example 9: A tour of format specifications
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

sales = 1875430.756
pass_rate = 0.8734
total = 1500
print(f"Sales: Rs {sales:,.2f}")
print(f"Pass rate: {pass_rate:.1%} | Token {7:03d}")
print(f"|{'Rice':<12}|{'45':>6}|{'BILL':^10}|")
print(f"|{total:>10,.2f}|")
print(f"{total=}", f"{total * 3 = }")
