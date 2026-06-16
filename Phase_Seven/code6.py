# program to print star patteren 
# *
# ***
# *****  for n=3

# tking input from user
n = int(input("Enter value of n : "))

# for difference of two
range_ = n*2

# for loop to print star pattern
for i in range(1,range_,2):
    print("*"*i)