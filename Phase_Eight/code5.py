
# python funtion which converts inches into cms.

def convert():
    # getting input from user
    val = float(input("Enter value i inches : "))

    # printing the result
    print(f"{val} inches in centimetres are {val*2.54}")

# calling function
convert()