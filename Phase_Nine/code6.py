# write program to make copy of a text file "copy_this.txt"

# reading content of the file 
with open("Phase_Nine/files/copy_this.txt", "r") as f:
    content = f.read()

# writing the content to new file read from orignal file
with open("Phase_Nine/files/copy_this(1).txt", "w") as f:
    f.write(content)
