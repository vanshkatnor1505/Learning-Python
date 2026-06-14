# create an empty dictionary. Allow 4 friends to enter their favorite programming language as value and use key as thier name.
# Assume names are unique.

# intializing empty dictionary
dictionary = {}

# for 4 friends
n = 4 
# if number of friends needs to be entered by user
"""
n = int(input(Enter the number of friends : ))
"""

# getting inputs and storing values
for i in range(n):
    key = input("Enter your name :")
    value = input("Enter your favorite programming language : ")
    dictionary[key] = value

# printing result
print(dictionary)