# Classes and Objects

# Classes: A template of creating object

# Basic class definition
class Person:
    # Class attribute (shared by all instances)
    species = "Homo sapiens"

    # Constructor method
    def __init__(self, name, age):
        # Instance attributes
        self.name = name
        self.age = age

    # Instance method
    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."
    
    # Method with parameters
    def have_birthday(self):
        self.age += 1
        return f"Happy birthday! {self.name} is now {self.age}."
    
# Creating objects (instances)
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

# Accessing attributes
print(person1.name)         # "Alice"
print(person1.age)          # 25

# Calling methods
print(person1.introduce())
print(person1.have_birthday())

# Class attributes
print(Person.species)       # "Homo sapiens"
print(person1.species)      # "Homo sapiens"

# Example:
class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance
        self.transaction_history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transaction_history.append(f"Deposited ${amount}")
            return f"Deposited ${amount}. New balance: ${self.balance}"
        else:
            return "Invalid deposit amount"
        
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.transaction_history.append(f"Withdrew ${amount}")
            return f"Withdrew ${amount}. New balance: ${self.balance}"
        else:
            return "Invalid withdrawal amount or insufficient funds"
        
    def get_balance(self):
        return f"Current balance: ${self.balance}"
    
    def get_transaction_history(self):
        return self.transaction_history
    
# Using the BankAccount class
account = BankAccount("12345", "Alice", 1000)
print(account.deposit(500))
print(account.withdraw(200))
print(account.get_balance())

# Exercise:
# 1.Create a simple game character class with health, attack andheal methods.

# Bushra Zolkepli code:
class Game:
    def __init__(self, name, health, attack, heal, ultimate_move):
        self.name = name
        self.health = health
        self.attack = attack
        self.heal = heal
        self.ultimate_move = ultimate_move

    def perform_attack(self, other):
        other.health -= self.attack
        return f"{self.name} attacked {other.name} for {self.attack} damage! {other.name} now has {other.health} health."

    def perform_heal_self(self):
        self.health += self.heal
        return f"{self.name} healed for {self.heal} points! {self.name} now has {self.health} health."

    def perform_heal(self, other):
        other.health += self.heal
        return f"{self.name} healed {other.name} for {self.heal}! {other.name} now has {other.health} health."

    def perform_ultimate_move(self, other):
        if self.ultimate_move >= other.health:
            other.health = 0
            return f"{self.name} used ultimate move and defeated {other.name}!"
        else:
            other.health -= self.ultimate_move
        return f"{self.name} used ultimate move on {other.name} for {self.ultimate_move} damage! {other.name} now has {other.health} health."

player1 = Game("Warrior", 100, 15, 10, 100)
player2 = Game("Mage", 80, 20, 5, 50)

print(player1.perform_attack(player2))
print(player2.perform_heal_self())
print(player2.perform_attack(player1))
print(player1.perform_heal(player2))
print(player1.perform_ultimate_move(player2))
print(player2.perform_ultimate_move(player1))

# Zarul code:

