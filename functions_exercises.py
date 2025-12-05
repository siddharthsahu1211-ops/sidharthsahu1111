# Exercise 1: Write a function named add that takes two arguments and prints their sum.
def add(a, b):
    print(a + b)

add(5, 3)
add(10, 20)


# Exercise 2: Modify the code below to print 0-9 on a single line using keyword arguments.
for i in range(10):
    print(i, end=" ")
print()


# Exercise 3: Write a function named add that takes two arguments and returns their sum.
def add_return(a, b):
    return a + b

result = add_return(5, 3)
print(result)
result = add_return(10, 20)
print(result)


# Exercise 4: Given a number x, create a function that uses global keyword to modify a global variable.
global_var = 10

def modify_global():
    global global_var
    global_var = 20

print("Before function call:", global_var)
modify_global()
print("After function call:", global_var)
