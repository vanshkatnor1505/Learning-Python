# write a recursive function to calculate the sum of first n natural numbers.

def sum_of_nautrals():
    # initializing sum as 0
    sum = 0

    # getting input from the user
    n = int(input("Enter nth number : "))

    # recursion
    for i in range(n+1):
        sum = sum + (i)

    # using for else loop to print the sum
    else:
        print(f" the sum of first {n} numbers is {sum}")

# calling the function
sum_of_nautrals()