records = [
    ("B101", "Kiran", 86, 92, "Python"),
    ("B102", "Meena", 74, 81, "C Programming"),
    ("B101", "Ravi", 65, 88, "Python"),
    ("B104", "", 105, 76, "Mathematics"),
    ("B105", "Sita", 90, 101, "")
]
valid_count = 0
invalid_count = 0
for record in records:
    roll, name, marks, attendance, course = record
    errors = []
    if sum(1 for item in records if item[0] == roll) > 1:
        errors.append("Duplicate roll number")
    if name == "":
        errors.append("Name is missing")
    if course == "":
        errors.append("Course is missing")
    if marks < 0 or marks > 100:
        errors.append("Marks out of range")
    if attendance < 0 or attendance > 100:
        errors.append("Attendance out of range")
    if len(errors) == 0:
        print(roll, name, "- VALID")
        valid_count = valid_count + 1
    else:
        print(roll, name, "- INVALID")
        for error in errors:

            print("  ", error)
        invalid_count = invalid_count + 1
print("Valid records:", valid_count)
print("Invalid records:", invalid_count)
