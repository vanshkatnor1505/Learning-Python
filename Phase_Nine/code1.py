# program to read the text from a given file "poems.txt" 
#  find out whether it contains the word "twinkle"

# opening file by location
f = open("Phase_Nine/files/poems.txt", "r")

# reading the opened file
poem = f.read()

# checking condition
if "twinkle" in poem:
    print("Twinkle is present")

else:
    print("Twinkle is not present")












