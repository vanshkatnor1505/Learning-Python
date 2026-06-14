# program to count the number of zeroes in tuple given by user

# intializing empty tuple (optional step using for better understanding of type conversion)
tuple_ = ()

# converting tuple to list using type conversion because tuple are immutable 
temp = list(tuple_)

# getting total number of elemnts to be stored 
total_elements = int(input("Enter total number of elements in tuple : "))

# for loop to append elements
for i in range(total_elements):
    numbers = int(input("Enter the elements of tuple : "))

    temp.append(numbers)

# type conversion back to tuple from list 
t = tuple(temp)

# counting number of zeroes using count()
zero_count = t.count(0)

# printing the result
print("Numbers of zeroes in tuple",zero_count)