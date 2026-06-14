# program to a sum a list with four numbers.

# initalizing empty array
list = []

# for loop to get 4 numbers
for i in range(4):
    numbers = int(input(f"Enter number {i+1} : "))

    list.append(numbers)

# adding the numbers
addition =  sum(list)

# printing the result
print(f"Sum of numbers {addition}")

