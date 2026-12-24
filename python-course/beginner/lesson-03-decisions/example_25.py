# Python Lesson 3: Decisions with if, elif and else
# Section: 18. Mini project: Meena's exam grade checker
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

# Exam grade checker for the school office
PASS_MARK = 40
name = input("Student name: ").strip().title()
text = input("Marks out of 100: ").strip()

if not name:
    print("Error: name is required")
elif not text.isdigit():
    print("Error: type marks as digits, for example 72")
elif int(text) > 100:
    print("Error: marks cannot be more than 100")
else:
    marks = int(text)
    if marks >= 90:
        grade, remark = "A+", "Outstanding!"
    elif marks >= 75:
        grade, remark = "A", "Very good"
    elif marks >= 60:
        grade, remark = "B", "Good"
    elif marks >= PASS_MARK:
        grade, remark = "C", "Pass"
    else:
        grade, remark = "F", "Do not give up. Retest guidance will follow."
    result = "PASS" if marks >= PASS_MARK else "FAIL"
    print(f"{name}: {marks} marks, grade {grade}, {result}. {remark}")
