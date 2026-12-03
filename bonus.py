num=int('3.5') #You have to comment this line to run the code below it, because it will throw an error

#ValueError: invalid literal for int() with base 10: '3.5'

#The error occurs because the string '3.5' represents a floating-point number, and the `int()` function cannot directly convert a string that contains a decimal point into an integer.
num=float('3.5')
intnum=int(num)
print(intnum)  