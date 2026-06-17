# program to convert Celsius to fahrenheit.
# fahrenheit = (celsius * 9/5) + 32

def conversion():
    # getting input from user
    celsius = float(input("Enter temperature in Celsius : "))

    # calculating farenheit
    fahrenheit = (celsius * 9/5) + 32

    #  print results
    print(fahrenheit)


# calling the function
conversion()

"""
ALTERNATIVE (Lesser flexibility in input )

def conversion(celsius):
    print((celsius * 9/5) + 32)

conversion(23)    
"""