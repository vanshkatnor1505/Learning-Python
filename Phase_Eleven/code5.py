# Write a class vector representing a vector of n dimentions. overloading the + and * operater which calculates the sum and the dot(.) product of them.
# Override the __len__() method on the vector to display the dimentions of the vector.


class Vector:
    def __init__(self, components):
        self.components = components

    # Overloading + operator for vector addition
    def __add__(self, other):
        result = []
        for i in range(len(self.components)):
            result.append(self.components[i] + other.components[i])
        return Vector(result)

    # Overloading * operator for dot product
    def __mul__(self, other):
        result = 0
        for i in range(len(self.components)):
            result += self.components[i] * other.components[i]
        return result

    # Overriding __len__() method to return dimensions
    def __len__(self):
        return len(self.components)

    def display(self):
        print(self.components)


# Creating vectors
v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])

# Vector addition
v3 = v1 + v2
print("Vector Addition:")
v3.display()

# Dot product
dot_product = v1 * v2
print("Dot Product:")
print(dot_product)

# Display dimensions
print("Dimensions of vector:")
print(len(v1))