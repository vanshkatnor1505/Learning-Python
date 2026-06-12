# Program to add , subract, multiply and divide two numbers
# also shows use of comparison operator and type checking

# input from the user for numbers
a = int(input("Enter the first number : "))
b = int(input("Enter the second number : "))

# performing the operations

# addition
addition = a + b

# subtraction
if(a > b):
    subtraction = a-b
else :
    subtraction = b-a

# multiplication
multiplication = a*b 

# division 
if (a>b):
    division = a/b
else:
    division = b/a

# printing the results
print("The addition of the two numbers is : ", addition)
print("The subtraction of the two numbers is : ", subtraction)
print("The multiplication of the two numbers is : ", multiplication)
print("The division of the two numbers is : ", division)          

