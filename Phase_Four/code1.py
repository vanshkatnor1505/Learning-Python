# program to store seven fruits in a list entered by the user.

# initializing empty list
list = []

# using for loop to get input from user and insert in list
for i in range(7):
    fruit = str(input("Enter your fruit : "))


    list.insert(i,fruit)


# print results        
print("Fruits list : ",list)          