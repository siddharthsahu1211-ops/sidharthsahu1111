# Exercise 1: Use the sys module to print the current Python version and platform.
import sys

print("Python version:")
print(sys.version)
print("\nPython platform:")
print(sys.platform)


# Exercise 2: Using randint create a random number x from 1 to 4. Then, print the number as a word.
from random import randint

x = randint(1, 4)

if x == 1:
    print("one")
elif x == 2:
    print("two")
elif x == 3:
    print("three")
elif x == 4:
    print("four")


# Exercise 3: Using the math modules sqrt function, print the square root of 90.
from math import sqrt

result = sqrt(90)
print(f"Square root of 90: {result}")


# Exercise 4: Using the os module, print the environment variables of the HOME directory.
import os

home_directory = os.getenv("HOME")
print(f"HOME directory: {home_directory}")
