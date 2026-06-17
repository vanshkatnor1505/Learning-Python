# python function to print first n lines of follwing pattern:
# ***
# **
# *   for n=3

def pattern():
    # getting input from user
    n = int(input("Enter value of n : "))

    # for loop to print the pattern
    for i in range(n+1):
        print(("*")*(n -(i)))

# calling function
pattern()