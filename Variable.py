print("Hello World")
print(456)

name = "Fadhili"
print(name)
age = 12

print(age)

print(age,name)

# Data types
# integers
a = 213
print(a)
# float
x = 12.5
print(x)
# string
b= input("Please enter a number between 1 and 10")
age1 = "19"
# boolean
is_off = True
is_on = False
# input from user
first_name = input("What is your first name?")
print(first_name)
weight = input("What is your weight?")
print (weight)
height = input("What is your height?")
print (height)

math_score = float(input("What is your math score?"))
science_score = float(input("What is your science score?"))
biology_score = float(input("What is your biology score?"))
english_score = float(input("What is your english score?"))
chemistry_score = float(input("What is your chemistry score?"))


total_score = math_score + science_score + biology_score + english_score + chemistry_score
print(total_score)
# take in a persons height and weight and calculate the persons BMI
# the BMI
weight = float(input("what is your weight in kg? "))
height = float(input("what is your height in meters? "))

# Calculate BMI
BMI = weight / (height ** 2)

# Display result
print("Your BMI is:", round(BMI, 2))

