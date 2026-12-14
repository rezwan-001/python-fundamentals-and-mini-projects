# My first small program using variables and print statements

full_name = "Alex"
age = 21
uni_name = "Example University"
course_name = "Applied Machine Learning"
is_enrolled = True
gpa = 4.0

print("\n--- My Profile ---")
print(f"Hello, {full_name}!")
print(f"You are {age} years old and study at {uni_name}.")
print(f"You are enrolled in {course_name}.")
print(f"Your GPA is {gpa:.2f}.")

if is_enrolled:
    print("Your registration is successful!")
else:
    print("You are not registered.")
