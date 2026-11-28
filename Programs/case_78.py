# Ward: name, occupied beds, total beds,
# available staff, required staff, available equipment, required equipment
wards = [
    ["General", 38, 40, 8, 10, 6, 6],
    ["ICU", 18, 20, 5, 8, 3, 5],
    ["Children", 20, 30, 6, 6, 4, 5],
    ["Emergency", 25, 25, 7, 9, 5, 5]
]
report = []
for ward in wards:
    name = ward[0]
    occupied = ward[1]
    beds = ward[2]
    staff_short = ward[4] - ward[3]
    equipment_short = ward[6] - ward[5]
    utilization = occupied * 100 / beds
    if staff_short < 0:
        staff_short = 0
    if equipment_short < 0:
        equipment_short = 0
    shortage_count = 0
    if staff_short > 0:
        shortage_count = shortage_count + 1
    if equipment_short > 0:
        shortage_count = shortage_count + 1
    if occupied > beds:
        shortage_count = shortage_count + 1
    report.append([name, utilization, staff_short,
                   equipment_short, shortage_count])
print("HOSPITAL WARD RESOURCE REPORT")
for item in report:

    print(item[0], "Utilization:", round(item[1], 1), "%",
          "Staff shortage:", item[2],
          "Equipment shortage:", item[3])
# Sort: more shortages first, then higher utilization
for i in range(len(report)):
    for j in range(len(report) - i - 1):
        if (report[j][4] < report[j + 1][4] or
            (report[j][4] == report[j + 1][4] and
             report[j][1] < report[j + 1][1])):
            report[j], report[j + 1] = report[j + 1], report[j]
print("\nPRIORITY ORDER")
for item in report:
    print(item[0], "Shortage count:", item[4])
