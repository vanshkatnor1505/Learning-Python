# python function to print multiplication table of a given number. 

def table(n):
    # for loop to print table
    for i in range(10):
        print(f"{n} * {i+1} = {n*(i+1)}")

# calling function to print table of 3
table(3)

"""
ALTERNATIVE (Better flexibility of input)

def table():

    # taking input from the user
    n = int(input("Enter number to print the table : "))

    # for loop to print table
    for i in range(10):
        print(f"{n} * {i+1} = {n*(i+1)}")

table()

"""