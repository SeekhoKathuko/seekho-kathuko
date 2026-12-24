# Python Lesson 2: Variables, Data Types and Input
# Section: Real-time scenario 4: Splitting a restaurant bill to the paisa
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

bill = 2347.00
people = 4
total_paise = round(bill * 110)      # x100 for paise, plus 10% tip
share = total_paise // people
extra = total_paise % people
print(f"Total: Rs {total_paise / 100:,.2f}")
print(f"{extra} pay Rs {(share + 1) / 100:.2f}, {people - extra} pay Rs {share / 100:.2f}")
check = extra * (share + 1) + (people - extra) * share
print("Adds up exactly:", check == total_paise)
