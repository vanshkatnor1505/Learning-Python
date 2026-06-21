# Write a class "Complex" to represent complex numbers, along with overloaded operators "+" and "*" which adds and multiplies them.

class complex:

    # getting real and imaginary part of complex using __init__
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return complex(
            self.real + other.real,
            self.imag + other.imag
        )
    
    def __mul__(self, other):
        return complex(
            (self.real * other.real) - (self.imag * other.imag),
            (self.real * other.imag) + (self.imag * other.real)
        )

    def display(self):
        print(f"{self.real} + {self.imag}")


c1 = complex(2,3)
c2 = complex(4,5)

c3 = c1 + c2
print("Addition : \n")
c3.display()

print("Multiplication : \n")
c4 = c1 * c2
c4.display()