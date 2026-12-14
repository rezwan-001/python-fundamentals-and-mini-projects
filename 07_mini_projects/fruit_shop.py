# A simple fruit shop menu using tuples, loops, and conditionals.

fruits = ("Apple", "Banana", "Cherry")
prices = (100, 50, 300)

print("Welcome to Fruits World!")
print("\nToday's menu:")
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}: {prices[index - 1]} BDT/kg")

while True:
    purchase = input("\nWould you like to purchase something? (Y/N): ").strip().lower()

    if purchase == "n":
        print("Thanks for visiting!")
        break
    elif purchase != "y":
        print("Please enter Y or N.")
        continue

    option = input("Select a fruit (1, 2, or 3): ").strip()

    if option not in ("1", "2", "3"):
        print("Invalid option.")
        continue

    index = int(option) - 1
    quantity = float(input(f"How many kilograms of {fruits[index]}? "))

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue

    total = prices[index] * quantity
    print(f"{quantity:g} kg of {fruits[index]} added to your cart.")
    print(f"Total: {total:.2f} BDT")
