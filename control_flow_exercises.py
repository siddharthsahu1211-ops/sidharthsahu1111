# Exercise 1: Work with Boolean values and comparison operators.
print("Boolean Values:")
is_true = True
is_false = False
print(f"is_true: {is_true}")
print(f"is_false: {is_false}")

print("\nComparison Examples:")
print(f"4 > 3: {4 > 3}")
print(f"10 > 10: {10 > 10}")
print(f"4 >= 3: {4 >= 3}")
print(f"10 >= 10: {10 >= 10}")
print(f"5 == 5: {5 == 5}")
print(f"5 != 3: {5 != 3}")


# Exercise 2: Use if statements to execute code based on a condition.
print("\nIf Statement Examples:")

x = 10
if x == 10:
    print("x is equal to 10")

y = 15
if y > 10:
    print("y is greater than 10")

z = 5
if z < 10:
    print("z is less than 10")


# Exercise 3: Use nested if statements.
print("\nNested If Statements:")

age = 25
if age >= 18:
    print("You are an adult")
    if age >= 65:
        print("You are a senior")
    else:
        print("You are working age")
else:
    print("You are a minor")


# Exercise 4: Use if and else statements.
print("\nIf-Else Statements:")

x = 6
if x > 7:
    print("x is greater than 7")
else:
    print("x is not greater than 7")

score = 50
if score >= 60:
    print("You passed")
else:
    print("You failed")


# Exercise 5: Use if, elif, and else statements.
print("\nIf-Elif-Else Statements:")

grade = 85
if grade >= 90:
    print("Grade: A")
elif grade >= 80:
    print("Grade: B")
elif grade >= 70:
    print("Grade: C")
elif grade >= 60:
    print("Grade: D")
else:
    print("Grade: F")

day = 3
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
else:
    print("Weekend")


# Exercise 6: Provide a value for x such that only the last print statement is executed.
print("\nMultiple If Statements:")

x = 6
if x > 6:
    print("x is greater than 6")
if x < 6:
    print("x is less than 6")
if x >= 6:
    print("x is greater than or equal to 6")


# Exercise 7: Use while loops to repeat code.
print("\nWhile Loop Examples:")

count = 0
while count < 5:
    print(count)
    count += 1

print("\nCounting down:")
num = 5
while num > 0:
    print(num)
    num -= 1


# Exercise 8: Use for loops to iterate.
print("\nFor Loop Examples:")

print("Numbers 0 to 4:")
for i in range(5):
    print(i)

print("\nNumbers 1 to 5:")
for i in range(1, 6):
    print(i)

print("\nIterating through a list:")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)


# Exercise 9: Use break statement to exit a loop.
print("\nBreak Statement:")

for i in range(10):
    if i == 5:
        break
    print(i)

count = 0
while True:
    print(count)
    count += 1
    if count >= 3:
        break


# Exercise 10: Use continue statement to skip iterations.
print("\nContinue Statement:")

print("Printing only even numbers:")
for i in range(10):
    if i % 2 != 0:
        continue
    print(i)

print("\nSkipping certain values:")
for i in range(1, 6):
    if i == 3:
        continue
    print(f"Number: {i}")


# Exercise 11: Use break to stop when reaching a number greater than 20.
print("\nBreak with Condition:")

x = 25
print(f"x is {x}")
for i in range(x + 1):
    if i > 20:
        break
    if i % 2 != 0:
        continue
    print(i)


# Exercise 12: Work with None value.
print("\nNone Value:")

result = None
print(f"result is None: {result is None}")

x = None
if x is None:
    print("x is None")
else:
    print("x is not None")

y = 10
if y is not None:
    print(f"y has a value: {y}")


# Exercise 13: Boolean operators - and, or, not.
print("\nBoolean Operators:")

x = 10
y = 5

print(f"x > 5 and y < 10: {x > 5 and y < 10}")
print(f"x > 15 or y < 10: {x > 15 or y < 10}")
print(f"not (x > 15): {not (x > 15)}")

age = 25
if age >= 18 and age < 65:
    print("You are of working age")

status = "active"
if status == "active" or status == "pending":
    print("Account is valid")


# Exercise 14: Complex control flow with multiple conditions.
print("\nComplex Control Flow:")

temperature = 75
humidity = 60

if temperature > 80:
    if humidity > 70:
        print("Hot and humid")
    else:
        print("Hot and dry")
elif temperature > 60:
    if humidity > 70:
        print("Warm and humid")
    else:
        print("Warm and dry")
else:
    if humidity > 70:
        print("Cold and humid")
    else:
        print("Cold and dry")


# Exercise 15: Given number x, determine if it's positive, negative, or zero.
print("\nNumber Classification:")

numbers = [5, -3, 0, 10, -7]
for x in numbers:
    if x > 0:
        print(f"{x} is positive")
    elif x < 0:
        print(f"{x} is negative")
    else:
        print(f"{x} is zero")
