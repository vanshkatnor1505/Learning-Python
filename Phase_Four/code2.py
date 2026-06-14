# program to accept marks of 6 students and display them in sorted manner

marks = []

for i in range(6):
    numbers = float(input(f"Enter Marks of student {i+1} "))

    marks.insert(i, numbers)

    marks.sort()


print(marks)    