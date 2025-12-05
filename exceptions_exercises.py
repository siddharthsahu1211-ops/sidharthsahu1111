# Exercise 1: Handle ValueError - converting invalid string to integer.
try:
    number = int("hello")
except ValueError:
    print("ValueError: Cannot convert 'hello' to an integer")


# Exercise 2: Handle TypeError - concatenating incompatible types.
try:
    result = "hello" + 5
except TypeError:
    print("TypeError: Cannot concatenate string and integer")


# Exercise 3: Handle NameError - using undefined variable.
try:
    print(undefined_variable)
except NameError:
    print("NameError: 'undefined_variable' is not defined")


# Exercise 4: Handle IndexError - accessing invalid list index.
try:
    my_list = [1, 2, 3]
    print(my_list[10])
except IndexError:
    print("IndexError: List index out of range")


# Exercise 5: Handle KeyError - accessing invalid dictionary key.
try:
    my_dict = {"name": "John", "age": 30}
    print(my_dict["email"])
except KeyError:
    print("KeyError: 'email' key not found in dictionary")


# Exercise 6: Handle multiple exceptions with a single try-except block.
try:
    x = int(input("Enter a number: "))
    result = 10 / x
    print(f"Result: {result}")
except ValueError:
    print("ValueError: Please enter a valid integer")
except ZeroDivisionError:
    print("ZeroDivisionError: Cannot divide by zero")
