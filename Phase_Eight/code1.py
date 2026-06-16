# program using functions to find greatest of three numbers

def greatest():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))

    print(max(a, b, c))

greatest()