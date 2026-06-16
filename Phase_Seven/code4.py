# program to find sum of n natural numbers using while loop.

# intializing empty sum
sum = 0

# input for n natural numbers
n = int(input("Enter Nth natural number : "))

# using for loop with else to calculate sum and print result 
for i in range(n):
    sum = sum + (i+1)
else:
    print(f"Sum of first {n} natural numbers is {sum}")