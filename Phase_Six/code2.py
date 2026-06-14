# Program to find out whether a student has passed or fialed.
# It requires total 40% and atleast 33% in each subject to pass.
# Assume 3 subjects and take marks as an input from user.

# getting inputs
Maths = float(input("Enter marks in maths : ")) 
Science = float(input("Enter marks in science : "))
English = float(input("Enter marks in English : "))

# assuming max marks per subject is 100
Percentage_maths = Maths
Percentage_science = Science
Percentage_english = English

# calculating overall percentage
total = ((Maths+Science+English)/300 ) * 100

# conditioning statements
if Percentage_maths < 33 or Percentage_english < 33 or Percentage_science < 33:
    print("Student is fail in one of the subjects")

elif total < 40:
    print("Student failed overall")

else:
    print("Student is pass in all subjects and overall")

    