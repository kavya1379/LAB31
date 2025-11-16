# Program to calculate average marks and grade

marks = []  # list to store marks

# Input marks for 5 subjects
for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

# Calculate average
average = sum(marks) / 5

# Determine grade
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Fail"

# Output results
print("\n----- Results -----")
print(f"Average Marks: {average:.2f}")
print(f"Grade: {grade}")
