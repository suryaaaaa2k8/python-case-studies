# Case Study 3: Attendance Recovery Computation

## Problem Statement
Create a Python program to calculate student attendance percentages, compare them with a minimum required attendance percentage, and estimate the number of extra attended recovery classes needed for students who are below the requirement.

## Objectives
- Store student attendance data using tuples and a list.
- Calculate attendance percentages.
- Use loops and conditional statements to classify attendance.
- Calculate extra recovery classes required to reach the threshold.
- Display an attendance report for multiple students.

## Assumptions
- The minimum attendance requirement is 75%.
- The data represents classes attended and classes conducted to date.
- Each recovery class is attended and increases both attended classes and the total number of classes by one.
- Recovery classes are calculated using a ceiling operation concept so the student reaches at least 75%, not a rounded approximation.
- This is a demonstration program; student data can be changed in the `students` list.

## Algorithm
1. Set the minimum attendance requirement to 75%.
2. Store student names, attended classes, and conducted classes in a list of tuples.
3. Print the report heading and requirement.
4. For each student, unpack the tuple.
5. Calculate attendance percentage as attended divided by conducted multiplied by 100.
6. If attendance is 75% or more, report that the requirement is satisfied and recovery classes are zero.
7. Otherwise, calculate the number of recovery classes needed, rounding up to the next whole class.
8. Display each student's attendance details and status.
9. Finish the report.

## Pseudocode
```
START
Set required_attendance = 75
Store student records in a list
Display report heading
FOR each student record
    Read name, attended, conducted
    Calculate percentage = attended / conducted * 100
    Display student details and percentage
    IF percentage >= required_attendance
        Display requirement satisfied and recovery = 0
    ELSE
        Calculate recovery classes, rounding up to a whole class
        Display below requirement and recovery classes
    END IF
END FOR
Display completion message
STOP
```

## Python Source
See `attendance_recovery.py` in this folder.

## Test Cases
See `Attendance_Recovery_Test_Cases.md`.
## Output Screenshot
Run `attendance_recovery.py` and save a screenshot of the terminal output in the `Output` folder as `Attendance_Recovery_Output.png`.
## Conclusion
The program calculates attendance percentages for multiple students and identifies students who meet or fall below the required attendance level. It also estimates the extra attended classes required for a student to reach the minimum attendance threshold, demonstrating tuples, lists, loops, calculations, and conditional statements in Python.
