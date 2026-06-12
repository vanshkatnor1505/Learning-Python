# check type of a variable assigned using input() function

# The input() function always returns a string, 
# so we need to convert it to the desired type if we want to use it as a different type.
x = input("Enter your input :")
y = int(input("Enter an integer :"))
z = float(input("Enter a float :"))


# Now we can check the type of the variables
print(type(x))
print(type(y))
print(type(z))