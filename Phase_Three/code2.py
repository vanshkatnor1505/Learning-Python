# program to fill in a letter template with name and date 

# letter = '''
#             Dear <|Name|>,
#             You are selected!
#             <|Date|>
#         '''

# importing datetime module 
from datetime import date

# getting todays date using date
today = date.today()

# making function to fill and print letter
def letter(name):
    print(f'''
            Dear {name},
            you are selected!
            {today}

        ''')

# calling function with "Vansh"
# "vansh" in quotes because Python treats quoted text as a string
letter("vansh")


