# Retail Billing with Multiple Discount Rules

products = [
    ("Laptop", "Electronics", 50000, 1),
    ("Headphones", "Electronics", 2000, 2),
    ("T-Shirt", "Clothing", 800, 3),
    ("Rice", "Grocery", 600, 2)
]

electronics_tax = 18
clothing_tax = 12
grocery_tax = 5

discount_rate = 0
maximum_discount = 1000
total_discount = 0
total_tax = 0
grand_total = 0

print("RETAIL BILLING SYSTEM")
print("--------------------")
subtotal = 0

for product in products:
    name, category, price, quantity = product
    item_total = price * quantity
    subtotal = subtotal + item_total

print("Subtotal: Rs.", subtotal)

if subtotal >= 50000:
    discount_rate = 10
elif subtotal >= 20000:
    discount_rate = 5
else:
    discount_rate = 0

discount = subtotal * discount_rate / 100

if discount > maximum_discount:
    discount = maximum_discount

total_discount = discount

print("Discount percentage:", discount_rate, "%")
print("Discount amount: Rs.", total_discount)
print("\nITEMIZED BILL")
print("--------------------")

for product in products:
    name, category, price, quantity = product
    item_total = price * quantity

    if category == "Electronics":
        tax_rate = electronics_tax
    elif category == "Clothing":
        tax_rate = clothing_tax
    elif category == "Grocery":
        tax_rate = grocery_tax
    else:
        tax_rate = 0

    item_tax = item_total * tax_rate / 100
    total_tax = total_tax + item_tax

    print(name, "| Quantity:", quantity,
          "| Price: Rs.", item_total,
          "| Tax:", tax_rate, "%",
          "| Tax amount: Rs.", item_tax)
    print("\nBILL SUMMARY")
print("--------------------")

grand_total = subtotal + total_tax - total_discount

print("Subtotal: Rs.", subtotal)
print("Total tax: Rs.", total_tax)
print("Total discount: Rs.", total_discount)
print("--------------------")
print("FINAL AMOUNT: Rs.", grand_total)

print("\nThank you for shopping!")