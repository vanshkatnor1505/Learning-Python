# program to convert Celsius to fahrenheit.
# fahrenheit = (celsius * 9/5) + 32

def conversion():
    celsius = float(input("Enter temperature in Celsius : "))

    fahrenheit = (celsius * 9/5) + 32

    print(fahrenheit)
    return 0

conversion()