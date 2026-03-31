from dataclasses import dataclass

# Define a data class
@dataclass
class Player:
    name: str
    age: int
    position: str


# Create a dataclass with ordering
@dataclass(order=True)
class Person:
    age: int
    name: str  # note: fields are compared in the order they are defined

from dataclasses import dataclass, replace

# Define an immutable dataclass
@dataclass(frozen=True)
class Person:
    name: str
    age: int

# Original object
p1 = Person(name="Fazil", age=23)
print("Original:", p1)

# Use dataclasses.replace() to create a new object with age changed
p2 = replace(p1, age=24)
print("Updated:", p2)



# Q1
# Convert this class into a dataclass:

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y


# Q2
# Add order=True to a dataclass Person with age and name and show how sorting works.


# Q3
# Demonstrate how to replace a field value using dataclasses.replace() for an immutable dataclass.