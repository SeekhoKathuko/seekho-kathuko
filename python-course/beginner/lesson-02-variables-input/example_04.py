# Python Lesson 2: Variables, Data Types and Input
# Section: Example 4: Packing laddoos into boxes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

laddoos = 47
box_size = 6
full_boxes = laddoos // box_size
left_over = laddoos % box_size
print("Full boxes:", full_boxes, "| Loose:", left_over)
print("Check:", full_boxes * box_size + left_over)
print("Exact:", laddoos / box_size)
