# Conditional Statement

# 1 if-else: 2 conditions
# 2 if-elif-else: more than 2 conditions

# Example 1:
age = 18

if age >= 18:
    print("You are an adult.")
else:
    print("You are minor.")

# Example 2:
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")

#3 and: both conditions must be True
#4 or: at least one condition must be True

# Example 3:
user_age = 25
has_license = True

if user_age >= 18 and has_license:
    print("You are allowed to dirve.")
else:
    print("You are not allowed to drive.")

# Example 4:
day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")
else:
    print("It's a weekday")

#5 Nested conditions: Condition within condition

# Example 5:
weather = "sunny"
temperature = 75

if weather == "sunny":
    if temperature > 70:
        print("It's sunny and warm.")
    else:
        print("It's sunny but cool.")

# Conditional Statements
# Operators:
# `=` Assignment
# `==` Equal to
# `===` Strict equality
# `!=` Not equal
# `>` Greater than
# `<` Less than
# `>=` Greater and equal to
# `<=` Less and equal to


# Exercise
# Write  a  program  that  categorizes  BMI  (Body  Mass  Index)  intounderweight(<18.5),  
# normal  weight(<24.9),  overweight(<29.9),  and 
# obesity(<30.0). (formula = kg/m^2)


# BMI Categorization Program (Voon Hui Shun code)
# Get user input
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))

# Calculate BMI
bmi = weight / (height ** 2)

# Categorize BMI
if bmi < 18.5:
    category = "Underweight"
elif bmi < 24.9:
    category = "Normal weight"
elif bmi < 29.9:
    category = "Overweight"
else:
    category = "Obesity"

# Display results
print(f"\nYour BMI: {bmi:.2f}")
print(f"Category: {category}")

# (MHaziq Kamal code)
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
formula = weight / (height ** 2)
round_2decimal = round(formula, 2)
print("Your BMI is:", round_2decimal)

if round_2decimal < 18.5:
    print("You are underweight.")
elif 18.5 <= round_2decimal < 24.9:
    print("You have a normal weight.")
elif 25 <= round_2decimal < 29.9:
    print("You are overweight.")
# This is my code. Why it doesn't print the if loop there?