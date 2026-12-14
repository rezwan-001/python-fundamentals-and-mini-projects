# Convert a weight value between kilograms and pounds.

weight = float(input("Enter your weight: "))
unit = input("Enter the unit (kg/lb): ").strip().lower()

if weight <= 0:
    print("Weight must be greater than zero.")
elif unit == "kg":
    converted_weight = weight * 2.20462
    print(f"Your weight is {converted_weight:.3f} lb.")
elif unit == "lb":
    converted_weight = weight / 2.20462
    print(f"Your weight is {converted_weight:.3f} kg.")
else:
    print("Invalid unit. Please enter kg or lb.")
