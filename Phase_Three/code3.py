# program to detect double space in a string and replace it with single spaces.

# example string
text =  "hello  hi hpo  w d sdhfedh  fidhifhh ufhr eucdj diej  "

# while function to detect and replace double spaces 
while "  " in text:
    # strings are immutable in pyton
    text = text.replace("  ", " ")

    print(text)    