import math
import random
import os

from random import choice, shuffle
from utils import greet, is_positive
from mypackage.helper import add_numbers


print("Math examples:")
print(math.sqrt(25))
print(math.ceil(4.2))
print(math.pi)


def roll_dice():
    return random.randint(1, 6)


print("\nDice rolls:")
for i in range(5):
    print(roll_dice())


print("\nOS examples:")
print("Current folder:", os.getcwd())
print("Files:", os.listdir())
print("Does utils.py exist?", os.path.exists("utils.py"))


print("\nChoice and shuffle:")
students = ["Aknazar", "Dias", "Ali"]
print(choice(students))

numbers = [1, 2, 3, 4, 5]
shuffle(numbers)
print(numbers)


print("\nMy own module:")
print(greet("Aknazar"))
print(is_positive(10))


print("\nMy own package:")
print(add_numbers(2, 3))