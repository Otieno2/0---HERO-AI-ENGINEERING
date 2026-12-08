inventory = [
    {"item": "Notebook", "category": "stationery", "qty": 12, "unit": 2.50},
    {"item": "Pen",      "category": "stationery", "qty": 40, "unit": 0.80},
    {"item": "Monitor",  "category": "electronics", "qty": 3,  "unit": 149.99},
    {"item": "Keyboard", "category": "electronics", "qty": 7,  "unit": 39.50},
    {"item": "Mouse",    "category": "electronics", "qty": 0,  "unit": 19.99},
]

print(f"{'ITEM':<10}{'CATEGORY':<14}{'QTY':>4}{'UNIT':>9}{'VALUE':>10}")
print("-" * 47)

total_value = 0.0
for row in inventory:
    value = row["qty"] * row["unit"]
    total_value = total_value + value
    print(f"{row['item']:<10}{row['category']:<14}{row['qty']:>4}{row['unit']:>9.2f}{value:>10.2f}")

print("-" * 47)
print(f"{'TOTAL':<28}{total_value:>19.2f}")

categories = set()
for row in inventory:
    categories.add(row["category"])
print("Categories:", ", ".join(sorted(categories)))
print("Lines:", len(inventory))
