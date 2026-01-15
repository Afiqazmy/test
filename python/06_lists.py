# Lists

# Lists: A set of data within square brackets [...]

# Example: 
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, 3.14, True]
empty_list = []

# Accessing Elements
print(fruits[0])                # "apple"
print(fruits[-1])               # "orange"
print(numbers[1:4])             # [2, 3, 4]
print(numbers[:3])              # [1, 2, 3]
print(numbers[2:])              # [3, 4, 5]

# Lists Operation: CRUD a list

# Example:
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, 3.14, True]
empty_list = []

fruits.append("grape")              # Add to end
fruits.insert(1, "kiwi")            # Insert at index
fruits.remove("banana")             # Remove by value
popped = fruits.pop()               # Remove and return last
fruits.sort()                       # Sort in place
fruits.reverse()                    # Reverse in place

# List operations
len(fruits)                         # Length
"apple" in fruits                   # Check membership
fruits + ["mango"]                  # Concatenation
fruits * 2                          # Repetition

print(len(fruits))

# Exercises: 
# 1. Create a grocery list and perform various operations.
# 2.Write a program that finds the largest and smallest number inlist.



# Haziq code
empty_list1 = []
for i in range(5):
    user_input = str(input("Enter a grocery item: "))
    user_input2 = int(input("Enter quantity: "))
    user_input = (user_input2, user_input)
    empty_list1.append(user_input)

empty_list1.sort()
print("Sorted list:", empty_list1)
print("Smallest number:", empty_list1[0])
print("Largest number:", empty_list1[-1])

# like this zarol? from my previous question


# Ghrishaa code
numbers = [9, 4, 7, 2, 8, 10, 34, 27, 63, 45, 82]
numbers.sort()
print("smallest :")
print(numbers[0])
print("largest :")
print(numbers[10])