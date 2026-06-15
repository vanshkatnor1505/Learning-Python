# Program that finds out whether a given name is present in list or not.

names = ["alok", "adam", "vansh", "mukesh", "mohit", "Ram"]

given_name = input("Enter name you want to check in list : ")

if any(given_name.lower() in name.lower() for name in names):
    print("name is present in list")

else:
    print("name is not in the list")