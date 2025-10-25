# ------------------------------------------
# Gradebook Project
# ------------------------------------------
# In this project, we practice using Python lists to store and organize 
data.
# Each section below corresponds to one of the listed tasks in your 
exercise.

# ------------------------------------------
# Create Some Lists:
# ------------------------------------------

# 1. Create a list called 'subjects' and fill it with the classes you are 
taking.
subjects = ["physics", "calculus", "poetry", "history"]

# 2. Create a list called 'grades' and fill it with your scores.
grades = [98, 97, 85, 88]

# 3. Manually create a two-dimensional list to combine subjects and 
grades.
# Each element is a sublist with [subject, grade].
gradebook = [
    ["physics", 98],
    ["calculus", 97],
    ["poetry", 85],
    ["history", 88]
]

# 4. Print gradebook to check that it looks correct.
print("Initial gradebook:", gradebook)

# ------------------------------------------
# Add More Subjects:
# ------------------------------------------

# 5. Add a new subject "computer science" with a perfect score of 100.
# Use .append() to add this new sublist to gradebook.
gradebook.append(["computer science", 100])

# 6. Add a new subject "visual arts" with a score of 93.
gradebook.append(["visual arts", 93])

# ------------------------------------------
# Modify The Gradebook:
# ------------------------------------------

# 7. The instructor added 5 bonus points to "visual arts".
# Access the grade (last element in gradebook) and add 5.
gradebook[-1][1] += 5

# 8. You switched "poetry" to a Pass/Fail grading option.
# First, remove the numeric grade value (85) for poetry.
gradebook[2].remove(85)

# 9. Then append the string "Pass" to that same sublist.
gradebook[2].append("Pass")

# ------------------------------------------
# One Big Gradebook:
# ------------------------------------------

# 10. Combine this semester's gradebook with last semester's grades.
# Create a list of last semester grades.
last_semester_gradebook = [
    ["politics", 80],
    ["latin", 96],
    ["dance", 97],
    ["architecture", 65]
]

# Combine both lists using +
full_gradebook = last_semester_gradebook + gradebook

# Print the completed gradebook
print("Full gradebook:", full_gradebook)

