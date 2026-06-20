# write a class "Programmer" for storing information of few programmers working at microsoft.

class programmer:
   company = "Microsoft"

    # using init constructor for easy entering of data
   def __init__(self, name):
      self.name= name
      
# for now storing data of 5 programmers
# basic syntax  
# object_name = programmer("name")
 
 
programmer1 = programmer("vansh")
programmer2 = programmer("Ram")
programmer3 = programmer("Manoj")
programmer4 = programmer("Mukesh")
programmer5 = programmer("Virat")

# printing the result 
print(programmer1.company, programmer1.name)
print(programmer2.company, programmer2.name)
print(programmer3.company, programmer3.name)
print(programmer4.company, programmer4.name)
print(programmer5.company, programmer5.name)





