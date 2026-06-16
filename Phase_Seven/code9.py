# program to print multiplication table of n using for loops in reversed order.

num = int(input("Enter number to prit reverse table : "))

for i in range(10):
    print(f"{num} * {10-i} = {(num)*(10-i)}\n")