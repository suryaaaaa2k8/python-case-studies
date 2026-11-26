
# Student Timetable Conflict Detection

timetable = [
    ("Monday", "Mathematics", "09:00", "10:00"),
    ("Monday", "Physics", "10:00", "11:00"),
    ("Monday", "Programming", "09:30", "10:30"),
    ("Tuesday", "English", "09:00", "10:00"),
    ("Tuesday", "Chemistry", "10:00", "11:00"),
    ("Tuesday", "Electronics", "09:30", "10:30"),
    ("Wednesday", "Python Lab", "11:00", "13:00"),
    ("Wednesday", "Web Development", "12:00", "13:00"),
    ("Thursday", "Mathematics", "09:00", "10:00"),
    ("Thursday", "English", "10:00", "11:00"),
    ("Friday", "Physics", "09:00", "10:00")
]

def time_to_minutes(time):
    hours, minutes = time.split(":")
    return int(hours) * 60 + int(minutes)

print("STUDENT TIMETABLE CONFLICT DETECTION")
print("-----------------------------------")

conflict_count = 0

for i in range(len(timetable)):
    for j in range(i + 1, len(timetable)):

        day1, subject1, start1, end1 = timetable[i]
        day2, subject2, start2, end2 = timetable[j]

        if day1 == day2:

            start1_minutes = time_to_minutes(start1)
            end1_minutes = time_to_minutes(end1)

            start2_minutes = time_to_minutes(start2)
            end2_minutes = time_to_minutes(end2)

            if start1_minutes < end2_minutes and start2_minutes < end1_minutes:

                conflict_count = conflict_count + 1

                print("\nCONFLICT DETECTED")
                print("Day:", day1)
                print("Class 1:", subject1, start1, "-", end1)
                print("Class 2:", subject2, start2, "-", end2)

print("\n-------------------------------")

if conflict_count == 0:
    print("No timetable conflicts found.")
else:
    print("Total conflicts detected:", conflict_count)

print("Timetable analysis completed.")
