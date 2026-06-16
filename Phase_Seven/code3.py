# program to find wether given number is prime or not.

# taking input number from user
num = int(input("Enter number to check prime : "))

# using 2,3,5 logic with conditional statements to find wether number is prime or not 
if num==2 or num==3 or num==5:
    print("number is prime")

elif num%2 != 0 and num%3 != 0 and num%5 != 0:
    print("number is prime")

else:
    print("number is not prime")