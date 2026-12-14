# A simple shopping cart with quantity-based price calculation.

foods = ["rice", "dal", "chicken", "beef"]
prices = [50, 40, 30, 20]

print("Today's menu:")
for food, price in zip(foods, prices):
    print(f"{food.title()}: {price} BDT per unit")

while True:
    item = input("\nEnter a food item (Q to quit): ").strip().lower()

    if item == "q":
        print("Thank you for visiting!")
        break

    if item not in foods:
        print("Food not available. Try again.")
        continue

    quantity = int(input("Enter the quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue

    index = foods.index(item)
    unit_price = prices[index]
    subtotal = unit_price * quantity

    # A 50% discount applies when ordering exactly 2 or 4 units.
    if quantity in (2, 4):
        discount = subtotal * 0.5
    else:
        discount = 0

    total = subtotal - discount

    print("\n---- Order Summary ----")
    print(f"Item: {item.title()}")
    print(f"Quantity: {quantity}")
    print(f"Subtotal: {subtotal:.2f} BDT")
    print(f"Discount: {discount:.2f} BDT")
    print(f"Final price: {total:.2f} BDT")
    print("Thank you for shopping!")
    break
