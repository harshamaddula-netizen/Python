students = [
    ("Arun", [65, 72, 48, 81], 82, "yes"),
    ("Bina", [35, 68, 74, 59], 88, "yes"),
    ("Chandru", [55, 62, 71, 80], 70, "yes"),
    ("Deepa", [61, 67, 73, 78], 85, "no")
]
for student in students:
    name, marks, attendance, prerequisite = student
    issues = []
    for i in range(len(marks)):
        if marks[i] < 40:
            issues.append("Subject " + str(i + 1) + " failed")
    if attendance < 75:
        issues.append("Attendance below 75%")
    if prerequisite != "yes":
        issues.append("Prerequisite not completed")
    print("\nStudent:", name)
    if len(issues) == 0:
        print("Progression: ELIGIBLE")
    else:
        print("Progression: NOT ELIGIBLE")
        for issue in issues:
            print("-", issue)
