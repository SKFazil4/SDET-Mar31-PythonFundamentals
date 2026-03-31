# Q1
# Write a program that:
# Takes user input
# Handles invalid integer input using try-except
from pydantic import NegativeInt


def check_input(user_input):
    try:
        value = int(user_input)
        print(value)
    except ValueError:
        print("Invalid input")
check_input('hello')

# Q2
# Write a function that:
# Divides two numbers
# Handles division by zero
# Returns "Error" instead of crashing

def make_division(num1, num2):
    try:
        print(num1//num2)
    except ZeroDivisionError:
        print("Denominator cannot be zero")
make_division(4,0)

# Q3
# Create a custom exception:
# Raise it if a number is negative
# Catch it and print a message

class NegativeNumber(Exception):
    pass

def find_negative_num(num):
    try:
        if num < 0:
            raise NegativeNumber("Negative numbers are not allowed!")
        else:
            print(f"Number is {num}")
    except NegativeNumber as e:
        print(e)
find_negative_num(-3)

