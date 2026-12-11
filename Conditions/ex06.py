#Exercise 6: Day name Take a number from 1 to 7 and print the day (1 = Monday … 7 = Sunday). Any other number prints “Invalid day”.

number=int(input('Enter number between 1 and 7:'))
if number==1:
    print('Monday')
elif number==2:
    print('Tuesday')
elif number==3:
    print('Wednesday')
elif number==4:
    print('Thursday')
elif number==5:
    print('Friday')
elif number==6:
    print('Saturday')
elif number==7:
    print('Sunday')
else:
    print('Invalid Number ')