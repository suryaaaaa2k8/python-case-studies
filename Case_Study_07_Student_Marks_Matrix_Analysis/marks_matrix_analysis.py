
# Student Marks Matrix Analysis

students = ["Aarav", "Diya", "Kiran", "Meera", "Rahul"]

subjects = ["Python", "Maths", "English", "Physics"]

marks = [
    [85, 90, 78, 88],
    [92, 87, 85, 95],
    [76, 80, 82, 79],
    [89, 95, 91, 92],
    [68, 72, 75, 70]
]

print("STUDENT MARKS MATRIX ANALYSIS")
print("--------------------------------")

# Student-wise total and average
student_totals = []
student_averages = []

for i in range(len(students)):
    total = 0

    for j in range(len(subjects)):
        total = total + marks[i][j]

    average = total / len(subjects)

    student_totals.append(total)
    student_averages.append(average)

    print("\nStudent:", students[i])
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))

# Find topper
top_index = 0

for i in range(1, len(students)):
    if student_totals[i] > student_totals[top_index]:
        top_index = i

print("\n--------------------------------")
print("CLASS TOPPER:", students[top_index])
print("Top Total:", student_totals[top_index])

# Subject-wise analysis
print("\nSUBJECT-WISE AVERAGES")
print("--------------------------------")

for j in range(len(subjects)):
    subject_total = 0

    for i in range(len(students)):
        subject_total = subject_total + marks[i][j]

    subject_average = subject_total / len(students)

    print(subjects[j], "Average:", round(subject_average, 2))

# Highest and lowest marks in the matrix
highest_mark = marks[0][0]
lowest_mark = marks[0][0]

for i in range(len(students)):
    for j in range(len(subjects)):
        if marks[i][j] > highest_mark:
            highest_mark = marks[i][j]

        if marks[i][j] < lowest_mark:
            lowest_mark = marks[i][j]

print("\n--------------------------------")
print("Highest Mark in Class:", highest_mark)
print("Lowest Mark in Class:", lowest_mark)

print("\nMarks matrix analysis completed.")
