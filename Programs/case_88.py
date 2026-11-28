products = ["Rice", "Oil", "Sugar"]
branches = ["Main", "East", "West"]
stock = [
    [120, 40, 80],
    [30, 90, 35],
    [50, 25, 20]
]
target = [
    [100, 60, 70],
    [50, 70, 40],
    [40, 40, 30]
]
print("SUGGESTED STOCK TRANSFERS")
for p in range(len(products)):
    surplus = []
    shortage = []
    for b in range(len(branches)):
        difference = stock[b][p] - target[b][p]
        if difference > 0:
            surplus.append([b, difference])
        elif difference < 0:
            shortage.append([b, -difference])
    for need in shortage:
        receiver = need[0]
        for supply in surplus:
            if need[1] > 0 and supply[1] > 0:
                amount = min(need[1], supply[1])
                print(products[p], amount, "units from",
                      branches[supply[0]], "to", branches[receiver])
                stock[supply[0]][p] = stock[supply[0]][p] - amount
                stock[receiver][p] = stock[receiver][p] + amount
                need[1] = need[1] - amount

                supply[1] = supply[1] - amount
print("\nFINAL STOCK")
for b in range(len(branches)):
    print(branches[b], stock[b])
