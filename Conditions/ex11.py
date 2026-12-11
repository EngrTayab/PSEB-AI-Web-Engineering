#Exercise 11: University admission A student is eligible if (Matric 60% or above and Inter 50% or above), or Entry test 70 or above. Take all three and print Eligible or Not eligible.

matric_marks=int(input('Enter matric marks:'))
inter_marks=int(input('Enter inter marks'))
test_marks=int(input('Enter test marks'))

if matric_marks>=60 and inter_marks>=50 or test_marks>=70:
    print('Eligible')
else:
    print('Not eligible')
    
    