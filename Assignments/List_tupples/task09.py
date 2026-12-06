original = [10, 20, 30]
ref = original
cl=original.copy()
c2=list(original)
c3=original[:]
original.append(40)
ref[0]=99
print(original)
print(ref)
print(cl)
print(c2)
print(c3)

#Original list  and ref  has been changed and cl list is same and cant change because cl is copy of original existing  list and any change after will not address to the cl 
