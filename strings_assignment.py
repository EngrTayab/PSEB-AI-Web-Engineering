#Task 1: Quotes

print('Quetta')
print("Quetta")

print("It's a sunny day in Lahore")
print(' Our teacher said "Well done"')

#Task 2: Variables and multiline strings

City='Bhawalpur'
print(City)

address='''House 12, Street 5 Model Town Bahawalpur'''
print(address)

#Task 3: Indexing
word = "Pakistan"
print(word[0])
print(word[3])
print(word[-1])

#Task 4: Loop through a string
city='Multan'
for i in city:
    print(i[0])
    
#Task 5: Length
city='Islamabad'
tomb='Minar e Pakistan' #It Characters are 14 and print 16 because len function also consider space  
print(len(city))
print(len(tomb)) 

#Task 6: in and not in
sentence = "Python is easy and fun"
print("easy" in sentence)
print("hard" not in sentence)
if 'fun' in sentence:
    print("Yes, 'fun' is present")
    
if 'boring' not in sentence:
    print("No, 'boring' is NOT present.")
    

#Task 7: Slice a city name
city='Faisalabad'
print(city[0:6])
print(city[:3])
print(city[6:])
print(city[-2:-5:-1])
print(city[-1])

#Task 8: Slice a phone number
phone = "0300-1234567"
print(phone[0:4])
print(phone[5:])
print(phone[9:])

#Part D: Modify strings
s = " welcome to python class "
print(s.strip())
print(s.strip().upper())
print('PYTHON IS FUN'.lower())

#Task 10: replace()
line = "I live in Lahore"

# Replace Lahore with Karachi
print(line.replace("Lahore", "Karachi"))

# Print original line again
print(line)

# Strings are immutable in Python, so replace()
# returns a new string and does not change the original string.

#Task 11: split()
# 1. Split at every comma
names = "Ali,Sara,Hamza"
print(names.split(","))

# 2. Split at every dash
cities = "Lahore-Multan-Quetta"
print(cities.split("-"))

#Task 12: Join strings with +
first = "Ayesha" 
last = "Khan"
print(first+last)
print(first+''+last)
print(f'Welcome,{first} {last}!')

#Task 13: Fix the error

age=20
#print("Ayesha is " + age) #TypeError: can only concatenate str (not "int") to str

print(f'Ayesha is {str(age)} years old')

#Task 14: Shop bill with f-strings
price = 250
qty = 3
print(f'Price:{float(price)}')
print (f'Total for {qty} items: {price*qty:.2f}')

#Task 15: Five escape characters
# 1. Use \" to print double quotes inside double quotes
print("She said \"Pakistan Zindabad\"")

# 2. Use \' to print single quote inside single quotes
print('It\'s a holiday today')

# 3. Use \\ to print a backslash
print("The path C:\\Users\\Ali")

# 4. Use \n for a new line
print("Lahore\nKarachi")

# 5. Use \t for a tab space
print("Name\tSara")

#Task 16: title() and capitalize()
# 1. Every word starts with a capital letter
print("minar e pakistan".title())

# 2. Only the first letter is capital
print("quetta".capitalize())

# 3. First convert to lowercase, then capitalize
print("ISLAMABAD".lower().capitalize())

#Task 17: count() and find()
text = "banana bread"

# 1. Count how many times "bread" appears
print(text.find("bread"))

# 2. Find how many times "a" appears
print(text.count("a"))

# 3. Find the index where "cake" appears
print(text.find("cake"))

# -1 means the substring was not found in the string.

#Task 18: startswith(), endswith(), isdigit() and isalpha()
# 1. Does "Bahawalpur" start with "Baha"?
print("Bahawalpur".startswith("Baha"))

# 2. Does "Bahawalpur" end with "pur"?
print("Bahawalpur".endswith("pur"))

# 3. Is "2026" all digits?
print("2026".isdigit())

# 4. Is "20 26" all digits?
print("20 26".isdigit())

# False because a space is not a digit.

# 5. Is "Lahore" all letters?
print("Lahore".isalpha())

# 6. Is "Lahore2026" all letters?
print("Lahore2026".isalpha())

#Task 19: join()

cities = ["Lahore", "Multan", "Quetta"]
print("-".join(cities))


words = ["Pakistan", "Zindabad"]
print(" ".join(words))

#Task 20 Bonus challenge: Clean an email address
email = " Hamza.Ali@Gmail.com "

cleand=email.strip().lower()
print(cleand)

print('@' in cleand)

print(cleand.endswith('.com') )

print(cleand.find('@'))

print(cleand.replace('@','at'))

username=cleand[0:9]

print(username)