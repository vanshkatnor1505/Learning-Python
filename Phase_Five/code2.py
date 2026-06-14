# program to input eight numbers from the user and display all unique number (once).

# using set for this problem because it only stores unique values.
numbers = set()

# getting input of eight numbers from the user
for i in range(8):
    user_input = int(input(f"Enter number {i+1} : "))

    # string values in set
    numbers.add(user_input)

# printing the unique numbers
print(f"Unique numbers are : {numbers}")    
