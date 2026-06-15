# write a program to calculate the grade of a student from his marks from the following scheme :
# 90 – 100 => Ex
# 80 – 90 => A
# 70 – 80 => B
# 60 – 70 =>C
# 50 – 60 => D
# <50 => F

marks = float(input("Enter Your marks : "))

if marks < 50:
    print("Student is fail having F grade")

elif marks > 50 and marks < 60:
    print("Student is having D grade")

elif marks > 60 and marks < 70:
    print("Student is having C grade")

elif marks > 70 and marks < 80:
    print("Student is having B grade")

elif marks > 80 and marks < 90:
    print("Student is having A grade")

else:
    print("Student is having excellent grade")