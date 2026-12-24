# Python Lesson 2: Variables, Data Types and Input
# Section: 14. Mini project: Lakshmi Stores bill calculator
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

SHOP = "LAKSHMI STORES, MADURAI"
GST_PERCENT = 5                  # example rate for practice
W = 36

customer = input("Customer name: ")
item1 = input("Item 1 name: ")
price1 = float(input("Item 1 price (Rs): "))
qty1 = int(input("Item 1 quantity: "))
item2 = input("Item 2 name: ")
price2 = float(input("Item 2 price (Rs): "))
qty2 = int(input("Item 2 quantity: "))
paid = float(input("Cash given (Rs): "))

amount1 = price1 * qty1
amount2 = price2 * qty2
subtotal = amount1 + amount2
gst = round(subtotal * GST_PERCENT / 100, 2)
total = round(subtotal + gst, 2)
change = round(paid - total, 2)

print()
print(f"{SHOP:^{W}}")
print(f"Customer: {customer}")
print("-" * W)
print(f"{'Item':<16}{'Qty':>5}{'Amount':>15}")
print(f"{item1:<16}{qty1:>5}{amount1:>15,.2f}")
print(f"{item2:<16}{qty2:>5}{amount2:>15,.2f}")
print("-" * W)
print(f"{'Subtotal':<21}{subtotal:>15,.2f}")
print(f"{'GST ' + str(GST_PERCENT) + '%':<21}{gst:>15,.2f}")
print(f"{'TOTAL':<21}{total:>15,.2f}")
print(f"{'Cash':<21}{paid:>15,.2f}")
print(f"{'Change':<21}{change:>15,.2f}")
print("=" * W)
print(f"{'Thank you, visit again!':^{W}}")
