#***Inputs***
plastic_types = [
    ("PET", 6),
    ("HDPE", 12),
    ("PP", 4),
]
total_earnings = 0

#***Asking the Waste Picker for his Weights***
print("=== Catador Earnings Calculator ===")
print("Enter the weight collected for each plastic type: ")

collected = []

for plastic, price in plastic_types:
    weight = float(input(f"Weight of {plastic} collected (kg): "))
    collected.append((plastic, price, weight))

#***The Calculation***
print("\n=== Results ===")

for plastic, price, weight in collected:
    earnings = weight * price
    total_earnings += earnings
    print(f"{plastic}: {weight}kg * {price}MZN = {earnings:.2f}MZN")

print(f"Total earned today : {total_earnings:.2f}MZN")

