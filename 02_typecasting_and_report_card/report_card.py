# Taking information from the user and converting input into numbers

name = input("Enter your name: ")
print("Semester Final Report Card")

name = input("What is your name? ").strip()
age = int(input("How old are you? "))
gpa = float(input("What is your GPA (0.00 to 4.00)? "))

print(f"{name} is a nice name!")
print(f"You are {age} years old.")

if 0 <= gpa <= 4:
    print(f"Your GPA is {gpa:.2f}.")
    if gpa == 4.0:
        print("Perfect GPA! Congratulations.")
    elif gpa >= 2.0:
        print("You passed.")
    else:
        print("You did not meet the passing GPA threshold.")
else:
    print("Please enter a GPA between 0.00 and 4.00.")
