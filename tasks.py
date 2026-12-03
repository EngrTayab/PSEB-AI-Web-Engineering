#This is single line comment
"""
This is a multi-line comment
for the task1.py file and this only pronts the string 
"""
print('Welcome to Python Class')  #This is inline comment

#Task2

name='Tayyab'
age=str(20)
city='Khanewal'
cgpa=str(3.7)
print(name,age,city,cgpa)
print('My name is '+ name + age + 'years old' +'my cgpa is'+ cgpa + 'from' + 'city')

#Task3
x,y,z= "Lahore", "Karachi" , "Quetta"
print(x,y,z)
a=b=c=0
print(a,b,c)

cities = ["Peshawar", "Multan", "Sialkot"]
city1,city2,city3=cities
print(city1,city2,city3)

#task4
'''2nd_place   my-name   class   _total   studentName   total marks

2nd_place, my-name, class, and total marks are invalid names.
Above are invalid because they contain special chars, spaces, and start with number and class is Reversed keyword. correct variable  are: second_place, my_name, total_marks

_total, and studentName are valid names.'''
#Task5
marks=85
print(marks)
Marks='Eighty Five'
print(Marks)
value=10
print(type(value))
value='ten'
print(type(value))

#Task6
StudentFirstName = "Sara"  # pascal case
student_first_name = "Sara"  # snake case
studentFirstName = "Sara"  # camel case

# In Python snake case used more

#Task7
x = 1
y = 2.8
z = 1j 
print(type(x))
print(type(y))
print(type(z))

#Task8
a = 35656222554887711
b = -3255522
c = 35e3
d = 12e4
e = -87.7e100


print(a, b, c, d, e)  # print the values of the variables
print(type(a), type(b), type(c), type(d), type(e))  # type of the variables

#task9
a = 17
b = 5

add = a + b
subtract = a - b
multiply = a * b
divide = a / b
floor_divide = a // b
modulus = a % b
power = a**b

print(add, subtract, multiply, divide, floor_divide, modulus, power)

#Task10

x = -7.65

print(abs(x))  # remove of negative sign
print(round(x, 1))  # round to 1 decimal place

print(pow(2, 10))
print(divmod(125, 60))

#Task11
z = 3 + 5j 
print(z.real)
print(z.imag)

#Task12
import random  # importing the random module

x = random.randrange(1, 10)  # smallest output: 1
y = random.randrange(1, 10)
z = random.randrange(1, 10)  # largest output: 9

print(x, y, z)

#Task 13
x = 1
y = 2.8 
print(float(x))
print(int(y)) # output: 2, because casting from float to int remove all value from . e.g, 3.9 -> 3
print(complex(x))

#Task14
# int() casting
print(int(1), type(int(1)))
print(int(2.8), type(int(2.8)))
print(int("3"), type(int("3")))

# float() casting
print(float(1), type(float(1)))
print(float(2.8), type(float(2.8)))
print(float("3"), type(float("3")))
print(float("4.2"), type(float("4.2")))

# str() casting
print(str(2), type(str(2)))
print(str(3.0), type(str(3.0)))

#Task15

# String addition
print("45" + "55")

# Integer addition
print(int("45") + int("55"))

# Convert age into string
age = 21
print("Ali is " + str(age) + " years old")

# Without str(), Python gives a TypeError because
# we cannot directly concatenate a string and an integer.

#Task16
price = "1250.50"
qty = "3"

# Convert text into numbers
price = float(price)
qty = int(qty)

subtotal=price*qty
print('Subtotal',subtotal)

# Add 10% Servervice charges
servicecharge=(subtotal*10)/100
TotalBill=subtotal+servicecharge

print('Total Bill',round(TotalBill,2))
