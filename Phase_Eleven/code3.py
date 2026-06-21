# Create a class "Employee" and add salary and increment prperties to it.
# write a method "salaryAfterincrement" method with a @property decorator with a setter which changes the value of increment based on the salary.

class Employee:
    # intializing __init__ constructor
    def __init__(self, salary, increment):
        self.salary = salary
        self.increment = increment

    # @property decorator
    @property
    def salaryAfterincrement(self):
        return self.salary + (self.salary * self.increment / 100)

    # to find increment from salary
    @salaryAfterincrement.setter
    def salaryAfterincrement(self, newSalary):
        self.increment = ((newSalary - self.salary) / self.salary) * 100


# Creating an object
emp = Employee(50000, 10)

# Getting salary after increment
print(emp.salaryAfterincrement)

# Changing salary after increment
emp.salaryAfterincrement = 60000

# Checking updated increment
print(emp.increment)