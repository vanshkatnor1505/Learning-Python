# program to print the contents of a directory using the os module.

# importing the os module to interact with the operating system
import os

# specifying the path of the directory to be listed
path = "Phase_One"  

# using the listdir() function to get the contents of the specified directory
contents = os.listdir(path)

# printing the contents of the directory
print(contents)
