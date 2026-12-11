#Exercise 9: Triangle checker Take three sides. If any two sides add up to no more than the third, print “Not a valid triangle”. Otherwise print its type: Equilateral (all equal), Isosceles (two equal) or Scalene (none equal).

side1=int(input('Enter one side of triangle'))
side2=int(input('Enter second side of triangle'))
side3=int(input('Enter third side of triangle'))

if side1==side2==side3:
    print('Equilateral Triangle')
elif side1 == side2 or side2 == side3 or side1 == side3:
    print('Isosceles triangle')
elif side1!=side2!=side3:
    print('None equal')
