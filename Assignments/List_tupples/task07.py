items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]
removed=items.remove('pen') #Pen at index O will be removed
print(items[0],items)
popped=items.pop()
print(popped,items)
items.pop(0)
print(items)
items.clear()
print(items)

#7 Sorting
numbers = [42, 7, 19, 88, 3, 56]
numbers.sort()
ass=sorted(numbers)
print(ass)
numbers.sort(reverse=True)
dess=sorted(numbers,reverse=True)
print(dess)

names = ["zara", "Ali", "bilal", "Hina"]
names.sort()
print(sorted(names))
#Hina comes before bilal because Python sorts uppercase letters before lowercase letters, so Hina comes before bilal.

names.sort(key=str.lower) 
print(names)