# A file contains a word "Donkey" multiple times.
# You need to write a program to replace this word with "#####" by updating same file.

# example donkey.txt
# donkey is a good animal. donkey is very usefull for transporting goods.


# opening text file to read its content
with open("Phase_Nine/files/donkey.txt", "r") as f:
    content = f.read() 

    # performing actions on the content
    content = content.lower()
    content = content.replace("donkey", "#####")

# writing content back to the file
with open("Phase_Nine/files/donkey.txt", "w") as f:
    f.write(f"{content}")