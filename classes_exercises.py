# Exercise 1: Create a simple class with attributes and methods.
class Dog:
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        print(f"{self.name} says woof!")
    
    def describe(self):
        print(f"{self.name} is {self.age} years old")


my_dog = Dog("Buddy", 3)
print(f"Dog name: {my_dog.name}")
print(f"Dog age: {my_dog.age}")
print(f"Species: {Dog.species}")

my_dog.bark()
my_dog.describe()


# Exercise 2: Create a class representing a person with methods.
class Person:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
    
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def introduce(self):
        print(f"Hello, my name is {self.full_name()} and I am {self.age} years old")


person = Person("John", "Doe", 30)
print(f"Full name: {person.full_name()}")
person.introduce()


# Exercise 3: Create a class for a bank account with methods to deposit and withdraw.
class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: ${amount}. New balance: ${self.balance}")
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"Withdrew: ${amount}. New balance: ${self.balance}")
    
    def get_balance(self):
        print(f"Account balance: ${self.balance}")


account = BankAccount("Alice", 1000)
account.get_balance()
account.deposit(500)
account.withdraw(200)
account.get_balance()


# Exercise 4: Check instance type using isinstance() and type().
my_dog = Dog("Max", 5)
person = Person("Jane", "Smith", 25)

print(f"Is my_dog an instance of Dog? {isinstance(my_dog, Dog)}")
print(f"Is person an instance of Person? {isinstance(person, Person)}")
print(f"Type of my_dog: {type(my_dog)}")
print(f"Type of person: {type(person)}")
