# Q1
# Create a Car class with:
# Attributes: make, model, year
# Method display_info() that prints all details
import datetime


class Car:
    total_cars = 0
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

        Car.total_cars += 1

    def display_info(self):
        print(self.make, self.model, self.year)

    def age(self):
        print(datetime.date.today().year - self.year)

# Q2
# Add a class attribute total_cars that counts how many Car objects have been created.

# Q3
# Add a method age() that calculates the car’s age based on the current year.