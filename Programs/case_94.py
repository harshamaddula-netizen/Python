# Area, demand, priority (1 = urgent, 2 = normal)
areas = [
    ("Village A", 120, 1),
    ("Village B", 80, 2),
    ("Village C", 100, 1),
    ("Village D", 60, 2)
]
stock = 250
# Sort areas by priority number
for i in range(len(areas)):
    for j in range(len(areas) - i - 1):
        if areas[j][2] > areas[j + 1][2]:
            areas[j], areas[j + 1] = areas[j + 1], areas[j]
print("RELIEF SUPPLY ALLOCATION")
for area in areas:
    name, demand, priority = area
    if stock >= demand:
        allocated = demand
    else:
        allocated = stock
    unmet = demand - allocated
    stock = stock - allocated
    print(name, "Demand:", demand,
          "Allocated:", allocated, "Unmet:", unmet)
print("Packets remaining:", stock)
