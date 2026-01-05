inventory = {
    "Laptop": {"price": 60000, "stock": 5},
    "Mouse": {"price": 500, "stock": 50},
    "Keyboard": {"price": 1500, "stock": 20}
}

# Sell product
product_to_sell = "Laptop"
quantity = 2

if inventory[product_to_sell]["stock"] >= quantity:
    inventory[product_to_sell]["stock"] -= quantity
    print("\nSale successful!")
else:
    print("\nInsufficient stock!")

# Total inventory value
total_value = 0
low_stock_items = []

for item, data in inventory.items():
    total_value += data["price"] * data["stock"]
    if data["stock"] < 10:
        low_stock_items.append(item)

print("Updated Inventory:", inventory)
print("Total Inventory Value:", total_value)
print("Low Stock Items:", low_stock_items)
