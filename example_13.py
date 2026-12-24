# Python Lesson 2: Variables, Data Types and Input
# Section: Example 13: Checking form fields and printing a receipt header
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

first, last = "Imran", "Qureshi"
mobile = "9876543210"
full_name = first + " " + last
print(full_name, len(full_name))
print("Mobile has 10 digits:", len(mobile) == 10)
print("=" * 24)
print("Customer: " + full_name)
print("Amount: Rs " + str(299))
