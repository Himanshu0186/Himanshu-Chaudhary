# 1.  Takes two numbers as input from the user
num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))

# 2.  Performs the basic mathematical operations on these two numbers:
# o	Addition
# o	Subtraction
# o	Multiplication
# o	Division

print("addition: ",num1+num2)
print("subtraction: ",num1-num2)
print("multiplication: ",num1*num2)
print("division: ",num1/num2)

#  Output:-
#
# C:\Users\CHAUDHARY\AppData\Local\Microsoft\WindowsApps\python3.11.exe "E:\tutedude.py\assignment .py\task.py"
# Enter first number: 10
# Enter second number: 5
# addition:  15.0
# subtraction:  5.0
# multiplication:  50.0
# division:  2.0




# Task 2: Create a Personalized Greeting
# Problem Statement: Write a Python program that:
# 1.  Takes a user's first name and last name as input.
# 2.  Concatenates the first name and last name into a full name.
# 3.  Prints a personalized greeting message using the full name.



first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")


full_name = first_name + " " + last_name
print("Hello,", full_name + "! Welcome to Python programming.")
