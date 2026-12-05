#Exercise 1: City list 

cities = ["Lahore", "Karachi", "Multan", "Quetta", "Peshawar"] 
print(cities[0])
print(cities[-1])
print(cities[1:4])

reversedlist=cities[::-1]
print('Reversed List',reversedlist)

#Exercise 2: Marks report
marks = [78, 92, 65, 88, 54] 
total=sum(marks)
average=sum(marks)/len(marks)
highest=max(marks)
lowest=min(marks)
above_70=0
for i in marks:
    if i>70:
        above_70+=1
print("highest Marsks:",highest)
print("lowest Marks:",lowest)
print('average marks:',average)
print('total marks:',total)
print(above_70)

#Exercise 3: Shopping list 
mylist=["bread", "milk", "eggs"]
mylist.append('rice')
mylist.insert(1,'sugar')
mylist.remove('milk')
popped= mylist.pop()
print('popped',popped)
print('Final List:',mylist)

#Exercise 4: Remove duplicates
nums = [3, 1, 3, 2, 1, 5] 
newlist=[]

for i in nums:
    if i not in newlist:
        newlist.append(i)
        
print('Removed duplicates',newlist)
    
#Exercise 5: Even and odd 

mlist=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
evenlist=[]
oddlist=[]

for i in mlist:
    if i%2==0:
        evenlist.append(i)
         
    else:
        oddlist.append(i) 
        
print("evenlist",evenlist) 
print("oddlist",oddlist)

#Exercise 6: Rotate a list 

r = [1, 2, 3, 4, 5]
rotated_r = r[2:] + r[:2]
print(rotated_r)


#Exercise 7: Copy or not? 
a = [1, 2, 3]
b=a
c=a.copy()

a.append(4)
print(a)
print(b)
print(c) #C cant change because we have created a new copy of existing list and any operation perform in existing list cant be in c 


#Exercise 8: Student record 
student = ("BSIT-12", "Sara", 88) 
rollno,name,marks=student
stdlist=list(student)
updated_marks=stdlist[2]=95

print(f'Rolno:{rollno} Name:{name} Marks:{updated_marks} ')

#Exercise 9: Vote counter 
votes = ("A", "B", "A", "C", "A", "B") 
print('A',votes.count('A'))
print('B',votes.count('B'))
print('C',votes.count('C'))
print('Fist C at index',votes.index('C'))

#Exercise 10: List of tuples 
students = [("Ali", 85), ("Sara", 92), ("Ahmed", 76), ("Hina", 64)] 
name,rollno=students

for i in students:
    print(i.name,i.rollno)
    
    


#Exercise 11: Second highest
# scores = [45, 82, 67, 91, 73] 

# highest_score=[]
# second_highest=[]

# for i in scores:
#     if scores>
