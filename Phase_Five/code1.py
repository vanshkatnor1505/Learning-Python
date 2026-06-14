# program to create a dictionary of hindi words with values as their english traslation. 
# Provide user with an option to look up


# example dictionary for this problem
dictionary = {
    "kida": "How are you?",
    "vadiya": "Fine",
    "idar aja": "Come here",
    "ki haal hai": "How are things?",
    "theek hai": "It is okay",
    "shukriya": "Thank you",
    "maaf karo": "Sorry / Forgive me",
    "chalo": "Let’s go",
    "ruk jao": "Wait",
    "hun ki karna": "What to do now?"
}

# listing keys so user can select word for its meaning
print(dictionary.keys())

# getting the world from user whose translation he wants 
user_input = str(input("Enter the word from word list to know its translation : "))

# conditioning input in case of wrong or unavailable input
if user_input in dictionary.keys():

    # Print result if word found in keys of dictionary
    print(dictionary[f"{user_input}"])

else:
    # print fallback if word is ot avialable
    print("Meaning of this word is not available in keys")    


