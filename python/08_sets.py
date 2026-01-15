# Sets

# A set of data within curly bracket {...}
# Unordered collection of elements

# Example:
fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 4, 5}

# Sets operations:
fruits.add("grape")             # Add element
fruits.remove("banana")         # Remove element
fruits.discard("kiwi")          # Remove if exists (no error)

print(fruits)

# Sets mathematic operations:
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))             # {1, 2, 3, 4, 5, 6}
print(set1.intersection(set2))      # {3, 4}
print(set1.difference(set2))        # {1, 2}

# Exercise:
# 1. Create a system that stores student grades as tuples (name, subject, grade) and uses sets to find unique subjects and students.

# Zarul code:
# Student grades stored as tuples
grades = [
    ("Alice", "Math", 85),
    ("Bob", "Science", 92),
    ("Alice", "Science", 78),
    ("Charlie", "Math", 90),
    ("Bob", "Math", 88),
    ("Alice", "English", 95)
]

# Find all unique students using sets
students = set()
for grade in grades:
    students.add(grade[0])  # grade[0] is the student name
print("Unique students:", students)

# Find all unique subjects using sets
subjects = set()
for grade in grades:
    subjects.add(grade[1])  # grade[1] is the subject
print("Unique subjects:", subjects)

# Find Alice's grades
alice_grades = []
for grade in grades:
    if grade[0] == "Alice":
        alice_grades.append((grade[1], grade[2]))  # (subject, grade)
print("Alice's grades:", alice_grades)