# Write a class "calculator" capable of finding square, cube and square root of a number.
# also add static method to greet user with hello.

# importing math to perform square root
import math 

class calculator:

    # function to perform square of the number 
    def square(self, num):
        self.num = num
        print(f"The square is {num*num}")

    # function to perform cube og the number
    def cube(self, num):
        self.num = num
        print(f"The cube of number is {num*num*num}")

    # function to perform squareroot of the number
    def sqrt(self, num):
        self.num = num 
        print(f"square root of number is {math.sqrt(num)} ")

# initializing object
number = calculator()

# calling object to get square root
number.sqrt(4)

# calling object to get square 
number.square(5)

# calling object to get cube 
number.cube(2)