
# MathWorks Challenge - Week 1
# Python Programming Fundamentals

# Exercise 1: Variables and Input/Output
print("Exercise 1: Personal Introduction")

name = input("Enter your name: ")
department = input("Enter your department: ")

print("Name:", name)
print("Department:", department)


# Exercise 2: Check Even or Odd
print("\nExercise 2: Even or Odd")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")


# Exercise 3: Positive, Negative or Zero
print("\nExercise 3: Number Checking")

number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("The number is zero")


# Exercise 4: Multiplication Table
print("\nExercise 4: Multiplication Table")

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# Exercise 5: Sum of Natural Numbers
print("\nExercise 5: Sum of Natural Numbers")

n = int(input("Enter the limit: "))
total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum =", total)
