# votes = 600
# if votes>5000:
#     print("You are an elected MCA")
# else:
#     print("sorry you are not an elected MCA")
#
# temperature = float(input("What is your temperature in degrees celsius?"))
# if temperature > 30 :
#     print("Its a hot day")
# else:
#     print("Its a cold day")
#
#
# age = float(input("What is your current age?"))
# if age > 18:
#     print("You are old enough to vote")
# else:
#     print("You are not old enough to vote")

# marks = float(input("What is your marks?"))
#
# if marks >80 and marks <=100:
#     print("You have an A")
# elif marks >=60 and marks <=79:
#     print("You have an B")
# elif marks >=50 and marks <=59:
#         print("You have an C")
# elif marks >=40 and marks <=49:
#     print("You have an D")
# elif marks >=0 and marks <=39:
#     print("You have an E")
#
# else:
#     print("Please enter a valid value between 0 and 100")

weight = float(input("what is your weight in kg? "))
height = float(input("what is your height in meters? "))
BMI = weight / (height ** 2)
print(BMI)
if BMI <=18.5 and BMI >= 24.9:
 print("You are normal")
elif BMI <=25 and BMI >=29.9:
 print("You are overweight")
elif BMI < 18.5:
 print("You are underweight")
else:
        print("You are obese")