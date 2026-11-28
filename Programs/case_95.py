material_available = 500       # in kg
material_per_unit = 2           # in kg
order_demand = 280
produced = 240
defective = 15
possible_units = material_available // material_per_unit
if possible_units < order_demand:
    production = possible_units
else:
    production = order_demand
shortage = order_demand - production
if produced > 0:
    defect_rate = defective * 100 / produced
else:
    defect_rate = 0
print("MANUFACTURING PRODUCTION REPORT")
print("Maximum possible units:", possible_units)
print("Order demand:", order_demand)
print("Production planned:", production)
print("Order shortage:", shortage)
print("Defective units:", defective)
print("Defect percentage:", round(defect_rate, 2), "%")
if defect_rate > 5:
    print("Quality status: Needs improvement")
else:
    print("Quality status: Acceptable")
