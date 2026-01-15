# Dictionaries

# Dictionaries:
# Key-value data structure
# Key need to be unique
# Value can be duplicate

student = {
    "name": "Alice",
    "age": 20,
    "grade": "A",
    "courses": ["Math", "Science", "English"]
}

# Accessing and modifying
print(student["name"])                  # "Alice"
print(student.get("age"))               # 20
student["age"] = 21                     # Modify value
student["email"] = "alice@email.com"    # Add new key-value

# Dictionaries Method:
keys = student.keys()                   # Get all keys
values = student.values()               # Get all values
items = student.items()                 # Get key-value pairs

print(keys)
print(values)
print(items)

# Iterating Dictionaries:
for key in student:
    print(f"{key}: {student[key]}")

for key, value in student.items():
    print(f"{key}: {value}")


# Nested dictionaries:
company = {
    "employees": {
        "john": {"age": 30, "department": "IT"},
        "jane": {"age": 25, "department": "HR"}
    },
    "departments": ["IT", "HR", "Finance"]
}

print(company["employees"].items())
print(company["departments"])
print(company["employees"]["john"]["age"])


# Exercises:
# 1.Create a dictionary called student_records with the following information:
# "student_001": name is "John", age is 19, major is "Computer Science", grades are [85, 92, 78]
# "student_002": name is "Sarah", age is 20, major is "Biology", grades are [90, 88, 95]  

# 2. Add a new student "student_003" with name "Mike", age 18, major "Math", grades [82, 79, 91]  

# 3. Update John's age to 20  

# 4. Loop through the dictionary and print each student's information in this format:
# "Student ID: [id], Name: [name], Major: [major]"


# Ibrahim code:
# Q4
#  for student_id, student_info in student_records.items(): 
#     print(f"Student ID: {student_id}") 
#     print(f" Name: {student_info["name"]}") 
#     print(f" Major: {student_info["major"]}") 
#     print()

