# write a program to wipe out the content of a file using python.

# using property of open function with write mode which clears the content of the file 
with open("Phase_Nine/files/clear_this.txt", "w") as f:
    # closing file safely 
    f.close()