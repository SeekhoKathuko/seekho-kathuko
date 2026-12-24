# Python Lesson 2: Variables, Data Types and Input
# Section: Real-time scenario 2: Call-centre talk time report
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

agent = input("Agent name: ")
total_seconds = int(input("Total talk time (seconds): "))
calls = int(input("Calls handled: "))

hours = total_seconds // 3600
minutes = total_seconds % 3600 // 60
seconds = total_seconds % 60
average = total_seconds / calls

print(f"{agent}: {hours:02d}:{minutes:02d}:{seconds:02d}")
print(f"Average per call: {int(average) // 60} min {int(average) % 60} sec")
