# Create a class "Pets" from a class "Animals" and further create a class "Dog" from "Pets".
# Add a method "Bark" to class "Dog"

class animals:

    def wild(self):
        print("Lion, tiger, cheetah")

    def friendly(self):
        print("dog, cat, parrot")

    def bark(self):
        print("Dog is barking")
    
class pets(animals):

    def meow(self):
        print("cat is saying meow")
    
class dog(pets):

    def bark(self):
        return super().bark()
        

sound = dog()

sound.bark()