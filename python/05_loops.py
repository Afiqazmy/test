# Loops

#1 For Loop: Known iteration
#2 While Loop: Unknown iteration

# Rule of Thumb:
# If you can count it use loop,
# If you are waiting for a condiiton use while loop

# Example 1: For Loop
for i in range(5):              # 0, 1, 2, 3, 4
    print (i)

for i in range(1,6):            # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):       # 0, 2, 4, 6, 8
    print(i)

# Example 2: While Loop 
count = 0
while count < 5:
    print(count)
    count += 1

#3 Loop control statement:
# Example 3:
for i in range(10):
    if i == 3:
        continue        # Skip this iteration
    if i == 7:
        break           # Exit the loop
    print(i)

#4 Nested Loop:
# Example 4:
for i in range(2):
    for j in range(3):
        print(f"({i}, {j})")


# Exercises:
#1 Create a multiplication table generator.
#2 Write a program
 

# (MHaziq Kamal code:)
number1 = int(input("Enter a number: "))
range1 = int(input("Enter the range: "))
for i in range(1, range1 + 1):
    print(f"{number1} x {i} = {number1 * i}")

# (Aqeel code:)
#Multiplication Table Generator
num = int(input("Enter a number: "))
limit = int(input("Enter the limit for multiplication table: "))

print(f"\nMultiplication Table for {num}")
for i in range(0, limit + 1):
    print(f"{num} x {i} = {num * i}")