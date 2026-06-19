# program to mine a log file and find out whether it contains "python" 
# find line in which python is written

# initializing word with the word we need to find
word = "python"

# reading the content of file to find the specific word
with open("Phase_Nine/files/log.txt", "r") as f:

    # enumerate() function to get line number
    for line_number, line in enumerate(f, start=1):
        if word in line:
            print(f"The word {word} found in line {line_number}")
