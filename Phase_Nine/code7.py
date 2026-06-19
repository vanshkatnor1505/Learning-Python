# write a program to find wether a file is identical and matches the content pf another file.

# read first file
with open("Phase_Nine/files/copy_this.txt", "r") as f:
    file1 = f.read()

# read second file 
with open("Phase_Nine/files/copy_this(1).txt", "r") as f:
    file2 = f.read()

# conditioning to chech whether files are same or not
if file1 == file2:
    print("Files are identical")
else:
    print("Files are not identical")