# Convert temperatures between Celsius and Fahrenheit.

temperature = float(input("Enter the temperature: "))
unit = input("Enter the current unit (C/F): ").strip().upper()

if unit == "C":
    converted_temperature = temperature * 9 / 5 + 32
    print(f"{temperature:.2f} C = {converted_temperature:.2f} F")
elif unit == "F":
    converted_temperature = (temperature - 32) * 5 / 9
    print(f"{temperature:.2f} F = {converted_temperature:.2f} C")
else:
    print("Invalid unit. Please enter C or F.")
