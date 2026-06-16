# program to greet all the person names stored in a list and which starts with S.
# l = ["Vansh", "Soham", "Sahil", "Rahul", "Ravi"]

l = ["Vansh", "Soham", "Sahil", "Rahul", "Ravi"]

# for loop to greet persons whose name starts with S
for i in range(len(l)):
    if "S" in l[i]:
        print("Greetings", l[i] ) 