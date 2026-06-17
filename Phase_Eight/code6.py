# python function to remove a given word from a list and strip it at the same time.

# list = [" helo ", "hi ", "wrong word ", "more words", "example word"]

def clean(list):
    # performing striping using strip method
    striped_list = [i.strip() for i in list]

    # condition to remove given word (assuming given word is "wrong word ")
    if "wrong word" in striped_list:
        striped_list.remove("wrong word")

        # printing the result
        print(striped_list)

# calling function and passing list to it.
clean([" helo ", "hi ", "wrong word ", "more words", "example word"])