# A basic BMI calculator
# BMI is a screening measure for adults, not a diagnosis

name = input("Enter your name: ").strip()
age = int(input("Enter your age: "))
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in metres: "))

if weight <= 0 or height <= 0:
    print("Weight and height must be positive values.")
else:
    bmi = weight / (height ** 2)
    print(f"{name}, your BMI is {bmi:.1f}.")

    if age < 18:
        print("Adult BMI categories are not intended for children and teenagers.")
    elif bmi < 18.5:
        print("BMI category: Underweight.")
    elif bmi < 25:
        print("BMI category: Healthy weight range.")
    elif bmi < 30:
        print("BMI category: Overweight.")
    else:
        print("BMI category: Obesity range.")

    print("BMI is only a screening measure before treatment measures, Discuss health concerns with a qualified clinician.")
