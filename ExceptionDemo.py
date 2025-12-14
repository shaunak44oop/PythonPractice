# try:
#     file = open("file.txt")
#     dict1 = {"Key1": "Val1"}
#     print(dict1["Key2"])
#
# except FileNotFoundError:
#     print("File is not there")
# except KeyError:
#     print("Key doesn't exist")
#
# else:
#     print("I am inside else block")
#
# finally:
#     print("I am inside finally block")

# height & weight display bmi= (weight/height)**2
try:
    height = int(input("Enter your height in cm: "))
    weight = float(input("Enter your weight in kg: "))
    BMI = (weight / height) ** 2
except ValueError:
    print("You have entered wrong input")
except ZeroDivisionError:
    print("You have entered wrong input")
else:
    print(f"Your BMI is: {BMI}")
finally:
    print("Success")