x,y=(3,7)
print(x,y)

# info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)
# name,age,city,program,gpa=info
# print(name,age,city,program,gpa)

# mytupple=(1, 2, 3, 4, 5, 6)
# mylist=list(mytupple)
# first,middle,last=mylist[0],mylist[1:5],mylist[-1]
# print(first,middle,last)

info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)
name, age, *rest = info
print(name, age, rest)

first, *middle, last = (1, 2, 3, 4, 5, 6)
print(first, middle, last)