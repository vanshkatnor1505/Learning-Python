# write a program to rename a file to "renamed_by_python.txt"

# importing os module 
import os

# reading content of the orignal file 
with open("Phase_Nine/files/file.txt", "r") as f:
    content = f.read()

# writting content of orignal file to renamed file
with open("Phase_Nine/files/renamed_by_python.txt", "w") as f:
    f.write(content)

# deleting orignal file 
os.remove("Phase_Nine/files/file.txt")