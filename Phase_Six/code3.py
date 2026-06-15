# A spam comment is defined as text containing following keywords:
# "Make a lot of money", "Buy now", "subscribe this", "Click this".
# write a program to detect these spams.

# example comment
comment = "hello how are you ? do you want to make a lot of money just by clicking adds. "

# keyword list
words = ["Make a lot of money", "Buy Now", "Subscribe This", "Click this"]

# conditioning along with conversion to lower case
if any(word.lower() in comment.lower() for word in words):
    print("Scam")
else:
    print("no scam")