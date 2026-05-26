import random

shopping_list = [
    ("arroz", 120),
    ("Feijao", 80),
    ("Oleo", 150),
    ("Pao", 200),
    ("Sal", 30)
]
random.shuffle(shopping_list)

budget = 500

bought_items = []

for item, price in shopping_list:
    if price <= budget:
        bought_items.append(item)
        budget -= price
    else:
        print(f"Skipped {item} - not enough budget!")
print("Items bought:", bought_items)
print("Available budget:", budget, "MZN")



