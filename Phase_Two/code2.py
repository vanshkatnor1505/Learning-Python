# Python program to find reminder when numbers are divided

# Input two numbers from user
a = int(input("Enter first Number : "))
b = int(input("Enter second Number : "))

# finding remainder when a is divided by b
remainder = a%b

# printing the result
# using f string to print the result
print(f"reminder is {remainder} when {a} is divided by {b}")