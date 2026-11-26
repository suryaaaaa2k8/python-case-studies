
# Attendance Recovery Computation

required_attendance = 75

students = [
    ("Aarav", 72, 100),
    ("Diya", 60, 80),
    ("Kiran", 45, 60),
    ("Meera", 38, 50),
    ("Rahul", 20, 30)
]

print("ATTENDANCE RECOVERY SYSTEM")
print("-------------------------")
print("Required attendance:", required_attendance, "%")

for student in students:
    name, attended, conducted = student
    percentage = (attended / conducted) * 100

    print("\nStudent:", name)
    print("Classes attended:", attended)
    print("Classes conducted:", conducted)
    print("Attendance percentage:", round(percentage, 2), "%")

    if percentage >= required_attendance:
        print("Status: Attendance requirement satisfied")
        print("Recovery classes needed: 0")
    else:
        recovery_needed = (
            required_attendance * conducted - 100 * attended
        ) / (100 - required_attendance)

        recovery_needed = int(recovery_needed)

        if (
            required_attendance * conducted - 100 * attended
        ) % (100 - required_attendance) != 0:
            recovery_needed = recovery_needed + 1

        print("Status: Below required attendance")
        print("Recovery classes needed to reach",
              required_attendance, "%:", recovery_needed)

print("\nAttendance analysis completed.")
