# Program to find factorial of a given number using while loop.

# initializing factorial with base value 1
factorial = 1

# taking input for number from user
num = int(input("Enter number to find factorial : "))

# using if else and for else to find factorial and print result
if num == 0:
    print("factoial of 0 is 1")

else:
    for i in range(num):
        factorial = factorial * (i+1)
    else:
        print(f"Factorial of {num} is {factorial}")