# program to print multiplication table of a given number using for and while loop.

# getting input of number for multiplication table
num = int(input("Enter number to gets multiplication table : "))

# for loop to generate multiplication table
for i in range(10):
    print(f"{num} * {i+1} = {(num)*(i+1)}\n")