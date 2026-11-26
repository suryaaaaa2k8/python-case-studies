# Manufacturing Cost and Profitability Analysis

print("MANUFACTURING COST AND PROFIT ANALYSIS")
print("-------------------------------------")

quantity = 50
material_cost_per_unit = 120
wastage_percentage = 8
labour_cost_per_unit = 40
machine_cost = 5000
target_profit_percentage = 20

material_cost = quantity * material_cost_per_unit

wastage_cost = material_cost * wastage_percentage / 100

labour_cost = quantity * labour_cost_per_unit

total_cost = material_cost + wastage_cost + labour_cost + machine_cost

selling_price_per_unit = float(
    input("Enter selling price per unit: ")
)

revenue = quantity * selling_price_per_unit

profit = revenue - total_cost

profit_percentage = (profit / total_cost) * 100

target_profit = total_cost * target_profit_percentage / 100

print("\nMANUFACTURING REPORT")
print("-------------------")

print("Production Quantity:", quantity)
print("Material Cost:", material_cost)
print("Wastage Cost:", wastage_cost)
print("Labour Cost:", labour_cost)
print("Machine Cost:", machine_cost)

print("Total Manufacturing Cost:", total_cost)
print("Total Revenue:", revenue)
print("Profit/Loss:", profit)

print("Profit Percentage:", round(profit_percentage, 2), "%")
print("Target Profit:", target_profit)

if profit >= target_profit:
    print("Profit target achieved.")
else:
    print("Profit target not achieved.")

print("\nAnalysis completed.")