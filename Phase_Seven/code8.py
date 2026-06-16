
# program to print star patteren 
# ***
# * *
# ***  for n=3

n = int(input("Enter value of n : "))

for i in range(1, n+1):
    if i%2 != 0:
        print("***")
    else:
        print("* *")    


"""
if pattern is 
***
* *
* *
***

for i in range(1, n+1):
    if i == 1 or i==n:
        print("***")
    else:
        print("* *")    


"""