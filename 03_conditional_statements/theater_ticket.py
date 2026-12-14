# A simple ticket price calculator using if, elif, and else

name = input("Enter your name: ").strip()
age = int(input("Enter your age: "))
has_ticket = input("Do you have a ticket? (Yes/No): ").strip().lower()

print(f" theater instructions for {name}:")

if has_ticket == "yes":
    print("You can enter the theater.")
else:
    print("You need a valid ticket to enter.")

if age >= 60:
    print("Age category: Senior.")
elif age >= 18:
    print("Age category: Adult.")
elif age >= 13:
    print("Age category: Junior.")
elif age >= 0:
    print("Age category: Child.")
else:
    print("Please enter a valid age.")

print(f"Happy watching, {name}!")
