# Write a class "Train" which has methods to book a ticket
# get fare information of train running under Indian railways.

class train:

    # adding static method to display welcome message
    @staticmethod
    def greet():
        print("Welcome User...")

    # static method to print info about trains 
    @staticmethod
    def info():
        # for now here is some demo data 
        print("here is info of available seats and running trians")
        print("Train 1  Avialable seats: AC = 12 , Sleeper = 23 , General=10 ")
        print("Train 2  Avialable seats: AC = 10 , Sleeper = 26 , General=0 ")
        print("Train 3  Avialable seats: AC = 2 , Sleeper = 0 , General=21 ")

    def book(self):
        # sumilating booking
        str(input("SELECT TRAIN TO BOOK SEAT : \n" \
        "Train 1 ---> A \n" \
        "Train 2 ---> B \n" \
        "Train 3 ---> C \n" \
        "Type A,B,C according to train : \n"))

        input("Enter specific seat number if needed else type No :  \n")

        print("your Booking is successfull ")


# intializing object
customers = train()

# Using greet (can also be done by __init__)
customers.greet()

# getting info about trains and available seats
customers.info()

# example simulation of booking procedure
customers.book()
    