#Exercise 3: Pass or fail Take a student’s marks out of 100. 40 or above is Pass; below 40 is Fail.

stu_marks=int(input('Enter marks(0-100)'))

if stu_marks>=40 and stu_marks <=100:
    print('Pass')
elif stu_marks<=40:
    print('fail')
else:
    print('Enter marks between 0-100')