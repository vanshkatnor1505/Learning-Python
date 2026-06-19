# write program to make copy of a text file "copy_this.txt"

with open("Phase_Nine/files/copy_this.txt", "r") as f:
    content = f.read()

with open("Phase_Nine/files/copy_this(1).txt", "w") as f:
    f.write(content)
