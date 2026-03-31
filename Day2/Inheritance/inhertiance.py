# Q1
# Create a Vehicle base class with start_engine() method.
# Create a Bike subclass that inherits from Vehicle and adds do_wheelie() method.

# Q2
# Override a method from the parent class (start_engine) in the child class Car so it prints extra info.

# Q3
# Demonstrate multiple inheritance with two base classes: Flyable and Swimmable, and a child class Duck.

class Vehicle:
    def start_engine(self):
        print("engine started")

class Bike(Vehicle):
    def do_wheelie(self):
        print("bike wheelie")

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started")

class Flyable:
    def can_fly(self):
        print("can fly")

class Swimmable:
    def can_swim(self):
        print("can swim")

class Duck(Flyable,Swimmable):
    pass

duck1 = Duck()
duck1.can_fly()
duck1.can_swim()