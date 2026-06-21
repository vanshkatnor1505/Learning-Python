# Create a class (2-D vector) and use it to create another class representing a 3-D vector.

class TwoDimentionalVector:
    
    # making function to be accesed
    def show(self):
        print("this is function of 2D vector class acessed by 3d vector class")


class ThreeDimentionalVector(TwoDimentionalVector):
    
    # using super to access function
    def show(self):
        return super().show()
    
# inbtializing the object
hello = ThreeDimentionalVector()

# printing result 
hello.show()
    