# Exercise 1: Check positive or negative
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# Exercise 2: Find even or odd
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Exercise 3: Find the largest of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Largest:", a)
else:
    print("Largest:", b)


# Exercise 4: Print numbers from 1 to 10
for i in range(1, 11):
    print(i)


# Exercise 5: Multiplication table
num = int(input("Enter a number for table: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)