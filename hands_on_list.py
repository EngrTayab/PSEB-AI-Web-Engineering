#Hands on Tasks  Table of 7 
n=7
tab=[]
for i in range(1,11):
    table=n*i
    tab.append(table)
print(tab)

#Copy or not?

a = [1, 2, 3]
b=a
c=a.copy()

a.append(4)
print(a)
print(b)
print(c) #C cant change because we have created a new copy of existing list and any operation perform in existing list cant be in c 

#Student record

student = ("BSSE-62", "Tayyab", 88) 
rollno,name,marks=student
print(f'Rolno:{rollno} Name:{name} Marks:{marks} ')

#Shopping cart

print('Shooping Cart')

cart=['Milk','Eggs','Bread','Butter']
cart.append('Cheese')
cart.remove('Eggs')
cart.insert(1,'Sugar')
print('Final Cart:',cart)
