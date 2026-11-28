students = [
    ("A101", "Anu", 92, 88, 180000),
    ("A102", "Bala", 85, 91, 120000),
    ("A103", "Charan", 78, 80, 240000),
    ("A104", "Divya", 88, 70, 100000),
    ("A105", "Esha", 90, 85, 300000),
    ("A106", "Farhan", 85, 91, 100000)
]
eligible = []
for student in students:
    roll, name, marks, attendance, income = student
    if marks >= 75 and attendance >= 75 and income <= 250000:
        eligible.append(student)
    else:
        print(name, "is not eligible")
# Bubble sort using the scholarship ranking rules
for i in range(len(eligible)):
    for j in range(len(eligible) - i - 1):
        a = eligible[j]
        b = eligible[j + 1]
        if (a[2] < b[2] or
            (a[2] == b[2] and a[3] < b[3]) or
            (a[2] == b[2] and a[3] == b[3] and a[4] > b[4]) or
            (a[2] == b[2] and a[3] == b[3] and
             a[4] == b[4] and a[0] > b[0])):
            eligible[j], eligible[j + 1] = eligible[j + 1], eligible[j]
print("\nSCHOLARSHIP SHORTLIST")
count = 0
for student in eligible:
    if count < 3:
        print(student[0], student[1], "Marks:", student[2],
              "Attendance:", student[3], "Income:", student[4])

        count = count + 1
print("Total selected:", count)
