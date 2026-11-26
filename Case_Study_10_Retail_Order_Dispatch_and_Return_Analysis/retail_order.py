# Retail Order Dispatch and Return Analysis

inventory = {
    "Laptop": 20,
    "Mouse": 50,
    "Keyboard": 30
}

orders = [
    ("ORD101", "Laptop", 5, 4, 1),
    ("ORD102", "Mouse", 10, 8, 2),
    ("ORD103", "Keyboard", 6, 6, 1),
    ("ORD104", "Laptop", 3, 5, 0)
]

print("RETAIL ORDER DISPATCH AND RETURN ANALYSIS")
print("---------------------------------------")

total_outstanding = 0
total_returns = 0
inconsistent_count = 0

for order_id, item, ordered, dispatched, returned in orders:

    print(f"\nOrder ID: {order_id}")

    if ordered < 0 or dispatched < 0 or returned < 0:
        print("Inconsistent Record: Negative quantity detected")
        inconsistent_count += 1
        continue

    if dispatched > ordered:
        print("Inconsistent Record: Dispatched quantity exceeds ordered quantity")
        inconsistent_count += 1
        continue

    if returned > dispatched:
        print("Inconsistent Record: Returned quantity exceeds dispatched quantity")
        inconsistent_count += 1
        continue

    outstanding = ordered - dispatched
    net_dispatch = dispatched - returned

    total_outstanding += outstanding
    total_returns += returned

    inventory[item] -= net_dispatch

    print(f"Item: {item}")
    print(f"Ordered: {ordered}")
    print(f"Dispatched: {dispatched}")
    print(f"Returned: {returned}")
    print(f"Outstanding: {outstanding}")
    print(f"Net dispatched: {net_dispatch}")
    print(f"Updated inventory of {item}: {inventory[item]}")

print("\nSUMMARY")
print("-------")
print(f"Total Outstanding Orders: {total_outstanding}")
print(f"Total Returned Quantity: {total_returns}")
print(f"Inconsistent Records: {inconsistent_count}")

print("\nFINAL INVENTORY")
print("---------------")

for item, quantity in inventory.items():
    print(f"{item}: {quantity}")