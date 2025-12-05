# Exercise 1: Use list methods to create a list named numbers with the numbers 4, 5, and 6.
numbers = [4, 5, 6]
print("List:", numbers)


# Exercise 2: Given a list named hidden, add 5, remove 2, and then sort.
hidden = [3, 2, 7, 2, 1]

hidden.append(5)
print("After append(5):", hidden)

hidden.remove(2)
print("After remove(2):", hidden)

hidden.sort()
print("After sort():", hidden)


# Exercise 3: Create a tuple and demonstrate that tuples are immutable by attempting to modify it.
my_tuple = (1, 2, 3)
print("Original tuple:", my_tuple)

converted_to_list = list(my_tuple)
converted_to_list.append(4)
modified_tuple = tuple(converted_to_list)
print("Modified tuple:", modified_tuple)


# Exercise 4: Work with sets - create a set, add elements, and find common elements.
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Set 1:", set1)
print("Set 2:", set2)

intersection = set1 & set2
print("Common elements (intersection):", intersection)

union = set1 | set2
print("All elements (union):", union)


# Exercise 5: Work with dictionaries - create, access, and modify.
person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

print("Dictionary:", person)
print("Name:", person["name"])

person["age"] = 31
person["email"] = "john@example.com"
print("Modified dictionary:", person)
