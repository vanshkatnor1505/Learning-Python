# Program top find greatest of four numbers entered by user

# using list method to find greatest.
numbers = []

# total numbers
n = 4

# for loop to get input from user and store inb numbers
for i in range(n):
    num = int(input(f"Enter number {i+1} : "))

    numbers.append(num)

# sort list so that greatest is at last
numbers.sort()

# printing last element of sorted list
print(numbers[n-1])

"""
# Using conditional statements to find greatest

a = int(input("Enter first number : "))
b = int(input("Enter Second number : "))
c = int(input("Enter Third number : "))
d = int(input("Enter Fourth number : "))

if a > b and a>c and a>d:
    print(a)
elif b>c and b>d:
    print(b)    
elif c>d:
    print(c)
else:
    print(d)    

"""