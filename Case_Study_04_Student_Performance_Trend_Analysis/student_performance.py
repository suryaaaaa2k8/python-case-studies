
# Student Performance Trend Analysis

subjects = ["Math", "English", "Physics", "Programming", "Chemistry"]

exam_marks = [
    [65, 72, 58, 80, 70],
    [70, 75, 62, 85, 74],
    [78, 82, 68, 90, 80]
]

exam_names = ["Unit Test 1", "Unit Test 2", "Unit Test 3"]

print("STUDENT PERFORMANCE TREND ANALYSIS")
print("--------------------------------")

# Calculate exam-wise averages
exam_averages = []

for i in range(len(exam_marks)):
    total = 0

    for mark in exam_marks[i]:
        total = total + mark

    average = total / len(subjects)
    exam_averages.append(average)

    print(exam_names[i], "Average:", round(average, 2))

# Calculate subject-wise averages
print("\nSUBJECT-WISE PERFORMANCE")
print("-----------------------")

subject_averages = []

for i in range(len(subjects)):
    total = 0

    for exam in exam_marks:
        total = total + exam[i]

    average = total / len(exam_marks)
    subject_averages.append(average)

    print(subjects[i], "Average:", round(average, 2))

# Calculate overall average
total_marks = 0
total_subjects = 0

for exam in exam_marks:
    for mark in exam:
        total_marks = total_marks + mark
        total_subjects = total_subjects + 1

overall_average = total_marks / total_subjects

print("\nOVERALL PERFORMANCE")
print("-----------------")
print("Overall average:", round(overall_average, 2), "%")

# Analyze performance trend
print("\nPERFORMANCE TREND")
print("----------------")

if exam_averages[-1] > exam_averages[0]:
    print("Performance is IMPROVING.")
elif exam_averages[-1] < exam_averages[0]:
    print("Performance is DECLINING.")
else:
    print("Performance is STABLE.")

improvement = exam_averages[-1] - exam_averages[0]

print("Change in average:", round(improvement, 2), "marks")

# Identify highest and lowest subject averages
highest = max(subject_averages)
lowest = min(subject_averages)

print("\nBest subject:",
      subjects[subject_averages.index(highest)],
      "-", round(highest, 2))

print("Weakest subject:",
      subjects[subject_averages.index(lowest)],
      "-", round(lowest, 2))

print("\nAnalysis completed.")
