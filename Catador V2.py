#***Inputs***
plastic_types = [
    ("PET", 6),
    ("HDPE", 12),
    ("PP", 4),
]
total_earnings = 0

#***Asking the Waste Picker for his Weights***
print("=== Catador Earnings Calculator ===")

def get_weight(plastic):
    while True:
        try:
            weight = float(input(f"Enter the weight for {plastic} collected (kg): ").replace(",", "."))
            if weight < 0:
                print("Weight cannot be negative. Try again.")
            else:
                return weight
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

collected = {}

print("Enter each plastic type you collected.")
print("Type 'done' when finished.\n")

price_lookup = dict(plastic_types)
valid_types = list(price_lookup.keys())

while True:
    plastic = input("Plastic type (or 'done' to finish): ").upper()
    if plastic == "DONE":
        break
    if plastic not in price_lookup:
        print(f"Unknown plastic '{plastic}'.")
        print(f"Valid types are: {', '.join(valid_types)}")
        continue
    weight = get_weight(plastic)
    if plastic in collected:
        print(f"{plastic} already entered ({collected[plastic]}kg).")
        merge = input("Add to existing weight? (yes/no): ").lower()
        if merge == "yes":
            collected[plastic] += weight
            print(f"Updated {plastic} to {collected[plastic]}kg).")
        else:
            print(f"Skipped. {plastic} remains at {collected[plastic]}kg.")
    else:
        collected[plastic] = weight

#***The Calculation***
print("\n=== Results ===")

price_lookup = dict(plastic_types)

for plastic, weight in collected.items():
    price = price_lookup.get(plastic, 0)
    earnings = weight * price
    total_earnings += earnings
    print(f"{plastic}: {weight}kg * {price}MZN = {earnings:.2f}MZN")

print(f"Total earned today : {total_earnings:.2f}MZN")

