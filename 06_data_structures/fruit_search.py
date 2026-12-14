# A small example of lists, tuples, sets, and searching

fruit_list = ["apple", "banana", "orange", "mango"]
fixed_fruits = ("apple", "banana", "orange")
fruit_set = {"apple", "banana", "orange", "mango"}

print("Available fruits:", fruit_list)
print("First fruit:", fruit_list[0])
print("Fixed fruit collection:", fixed_fruits)

fruit = input("Searching for a fruit: ").strip().lower()

while fruit not in fruit_set:
    print(f"{fruit} was not found.")
    fruit = input("Try another fruit: ").strip().lower()

print(f"{fruit} was found!")
