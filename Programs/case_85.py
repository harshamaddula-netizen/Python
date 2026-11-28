# Course, room, period, students, room capacity
timetable = [
    ("Python", "R101", "9AM", 55, 60),
    ("Maths", "R102", "9AM", 45, 50),
    ("Physics", "R101", "9AM", 40, 60),
    ("English", "R103", "10AM", 35, 30),
    ("Chemistry", "R102", "11AM", 42, 50)
]
errors = 0
print("CAPACITY CHECK")
for item in timetable:
    course, room, period, students, capacity = item
    if students > capacity:
        print(course, "exceeds room capacity by", students - capacity)
        errors = errors + 1
print("\nROOM CLASH CHECK")
for i in range(len(timetable)):
    for j in range(i + 1, len(timetable)):
        first = timetable[i]
        second = timetable[j]
        if first[1] == second[1] and first[2] == second[2]:
            print(first[0], "and", second[0],
                  "have a clash in", first[1], first[2])
            errors = errors + 1
if errors == 0:
    print("Timetable is valid")
else:
    print("Total problems found:", errors)
