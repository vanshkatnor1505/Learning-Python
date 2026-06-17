# program using functions to find greatest of three numbers

def greatest():
    # getting inputs from user
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    
    # printing greatest number
    print(max(a, b, c))

# calling the function
greatest()

"""
# ALTERNATIVE (lesser flexibility of input)

def greatest(a,b,c):
    print(max(a,b,c))

greatest(2,4,7)

"""