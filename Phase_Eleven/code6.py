# Write __str__() method to print the vector :
# 7i + 8j + 10k
# assume vector for three dimentions for this problem.


class Vector:
    # intializing __init__ constructor to get values of x, y, z 
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    # Overriding __str__() method
    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"

# Creating a vector object
v = Vector(7, 8, 10)

# Printing vector
print(v)