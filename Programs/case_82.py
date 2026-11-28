# Candidate: name, academic marks, assessment, attendance, eligible
candidates = [
    ("Asha", 82, 88, 90, "yes"),
    ("Bharat", 91, 75, 82, "yes"),
    ("Chitra", 72, 68, 78, "yes"),
    ("Deepak", 88, 92, 70, "yes"),
    ("Farah", 79, 84, 86, "yes")
]
qualified = []
for candidate in candidates:
    name, marks, assessment, attendance, eligible = candidate
    if marks >= 65 and assessment >= 60 and attendance >= 75 and eligible == "yes":
        score = marks * 0.60 + assessment * 0.40
        qualified.append([name, score, attendance])
    else:
        print(name, "is not qualified")
for i in range(len(qualified)):
    for j in range(len(qualified) - i - 1):
        a = qualified[j]
        b = qualified[j + 1]
        if (a[1] < b[1] or
            (a[1] == b[1] and a[2] < b[2]) or
            (a[1] == b[1] and a[2] == b[2] and a[0] > b[0])):
            qualified[j], qualified[j + 1] = qualified[j + 1], qualified[j]
print("\nINTERNSHIP CANDIDATE RANKING")
rank = 1
for candidate in qualified:
    print(rank, candidate[0], "Score:", round(candidate[1], 2),
          "Attendance:", candidate[2])

    rank = rank + 1
