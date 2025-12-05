#Use the print function to print the following values: 123, 1.234, Hello, World!. You can do this with 3 separate print calls, each on a new line.
print(123)
print(1.234)
print("Hello, World!")  


#Create a variable with an integer value, a variable with a float value, and a variable with a string value. Print all three on a single line. Additionally, reassign the variable existing_variable to a new value.
# Create variables with different data types
integer_value = 42
float_value = 3.14
string_value = "Python Lesson"
existing_variable = 500 
print(integer_value, float_value, string_value)
existing_variable = 999 
name = input("Please enter your name: ")
print(f"Hello, {name}! Welcome to Python.")


# Given the variable x and the variable y which have been set for you, write the following
# Print the value of x multiplied by y
# Print the value of the output of step 1 divided by 1.5
# Print the value of the output of step 2 plus by 20
# Print the value of the output of step 3 minus 10

x = 5
y = 10
step1 = x * y
print("Step 1 (x * y):", step1)
step2 = step1 / 1.5
print("Step 2 (step1 / 1.5):", step2)
step3 = step2 + 20
print("Step 3 (step2 + 20):", step3)
step4 = step3 - 10
print("Step 4 (step3 - 10):", step4)


# Given the variable x, use the assignment shortcuts to modify its value with the following operations:
# Multiply x by 3
# Divide x by 2
# Add 10 to x
x = 4
print("Initial value of x:", x)
x *= 3
print("After multiplying by 3 (x *= 3):", x) 
x /= 2
print("After dividing by 2 (x /= 2):", x) 
x += 10
print("After adding 10 (x += 10):", x) 


#
print((2 + 2) * 2, "= 8")
# result is confusing:
print((2 + 2) ** 2, "= 16 (Result shown in tutorial is likely a typo)")
print((1 + 1) * (1 + 1), "= 4")

# Provide a value for x such that only the last print statement is executed.
x = 6 
if x > 6:
    print('x is greater than 6')
if x < 6:
    print('x is less than 6')
if x >= 6:
    print('x is greater than or equal to 6')

#     Given a number x, print out the following:

# If x is positive, print out x is positive.

# If x is negative, print out x is negative.

# If x is 0, print out x is 0.

# Test values (try changing this to -5, 0, or 10 to see different results)

x = 5
if x > 0:
    print('x is positive')
elif x < 0:
    print('x is negative')
else: 
    print('x is 0')


# Write a while loop that prints out the numbers 0 to 9.
count = 0
while count < 10:
    print(count)
    count += 1

# Write a for loop that prints out the numbers 0 to 9
for i in range(10):
    print(i)
# Given a number x, use continue to print out even numbers from 0 to x. Use break to stop if you reach a number greater than 20.
x = 25 
print('x is', x)
for i in range(x + 1):
    if i > 20:
        break
    if i % 2 != 0:
        continue
    print(i)    

# Given the variables x, y, and z, print the sum of the values that are not None.
# Test values (try changing one or more to None)
x = 10
y = None
z = 5

print(x, y, z)
total_sum = 0
if x is not None:
    total_sum += x
    
if y is not None:
    total_sum += y
    
if z is not None:
    total_sum += z
    
print("The sum of non-None values is:", total_sum)


# Given the variables x, y, and z print the following:
# If x AND y are greater than 10, print step 1 is True.
# If z OR y is greater than x, print step 2 is True.
# If step 2 is False, print step 2 is False.
x = 15
y = 12
z = 5

print(x, y, z)
if x > 10 and y > 10:
    print("step 1 is True")
step_2_result = z > x or y > x
if step_2_result:
    print("step 2 is True")
else:
    print("step 2 is False")