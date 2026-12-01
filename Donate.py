age = int(input("Please enter your age: "))

weight = float(input("Please enter your weight in kg: "))

if age >= 18 and age <= 50 and weight >= 50:
    print("You are eligible to donate blood.")
else:
    print("You are not eligible to donate blood.")

    print("---Blood Donation ---")
    print("\n Age: ", age)
    print(" Weight: ", weight)
    