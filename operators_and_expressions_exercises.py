# Exercise 1: Demonstrate basic arithmetic operators - addition, subtraction, multiplication, division.
print("Addition:")
print(1 + 1)
print(1.5 + 1.5)
print(1.5 + 1)

print("\nSubtraction:")
print(10 - 5)
print(7.5 - 2.5)

print("\nMultiplication:")
print(3 * 4)
print(2.5 * 2)

print("\nDivision:")
print(10 / 2)
print(7 / 2)


# Exercise 2: Demonstrate floor division, modulo (remainder), and exponentiation.
print("\nFloor Division:")
print(4 // 2)
print(1.5 // 1.1)
print(10 // 3)

print("\nModulo (Remainder):")
print(10 % 3)
print(7 % 2)
print(15 % 4)

print("\nExponentiation (Power):")
print(2 ** 3)
print(5 ** 2)
print(10 ** 3)


# Exercise 3: Given variables x and y, perform step-by-step arithmetic operations.
x = 5
y = 10

step1 = x * y
print(f"\nStep 1 (x * y): {step1}")

step2 = step1 / 1.5
print(f"Step 2 (step1 / 1.5): {step2}")

step3 = step2 + 20
print(f"Step 3 (step2 + 20): {step3}")

step4 = step3 - 10
print(f"Step 4 (step3 - 10): {step4}")


# Exercise 4: Use assignment shortcuts (+=, -=, *=, /=) to modify variables.
print("\nAssignment Shortcuts:")

x = 1
print(f"Initial x: {x}")
x += 1
print(f"After x += 1: {x}")

x = 10
print(f"\nInitial x: {x}")
x -= 3
print(f"After x -= 3: {x}")

x = 5
print(f"\nInitial x: {x}")
x *= 2
print(f"After x *= 2: {x}")

x = 20
print(f"\nInitial x: {x}")
x /= 4
print(f"After x /= 4: {x}")


# Exercise 5: Demonstrate order of operations (PEMDAS).
print("\nOrder of Operations:")

result1 = (2 + 2) * 2
print(f"(2 + 2) * 2 = {result1}")

result2 = (2 + 2) ** 2
print(f"(2 + 2) ** 2 = {result2}")

result3 = (1 + 1) * (1 + 1)
print(f"(1 + 1) * (1 + 1) = {result3}")

result4 = 2 + 2 * 3
print(f"2 + 2 * 3 = {result4}")

result5 = (2 + 2) * 3
print(f"(2 + 2) * 3 = {result5}")


# Exercise 6: Comparison operators - comparing values to return True or False.
print("\nComparison Operators:")

print(f"5 > 3: {5 > 3}")
print(f"5 < 3: {5 < 3}")
print(f"5 == 5: {5 == 5}")
print(f"5 != 3: {5 != 3}")
print(f"5 >= 5: {5 >= 5}")
print(f"5 <= 3: {5 <= 3}")


# Exercise 7: Logical operators - combining boolean expressions.
print("\nLogical Operators:")

x = 10
print(f"x > 5 and x < 15: {x > 5 and x < 15}")
print(f"x > 15 or x < 5: {x > 15 or x < 5}")
print(f"not (x > 15): {not (x > 15)}")


# Exercise 8: String concatenation and repetition with operators.
print("\nString Operations:")

str1 = "Hello"
str2 = "World"
result = str1 + " " + str2
print(f"Concatenation: {result}")

repeated = "Ha" * 3
print(f"Repetition: {repeated}")


# Exercise 9: Type conversion in expressions.
print("\nType Conversion:")

int_num = 5
float_num = 2.5
result = int_num + float_num
print(f"5 + 2.5 = {result} (type: {type(result).__name__})")

string_num = "10"
int_converted = int(string_num)
result = int_converted + 5
print(f"int('10') + 5 = {result}")


# Exercise 10: Complex expressions combining multiple operators.
print("\nComplex Expressions:")

a = 20
b = 3
c = 4

result = (a + b) * c - (a // b)
print(f"(20 + 3) * 4 - (20 // 3) = {result}")

result = a ** 2 + b ** 2
print(f"20 ** 2 + 3 ** 2 = {result}")

result = (a - b) * c + (a % b)
print(f"(20 - 3) * 4 + (20 % 3) = {result}")
