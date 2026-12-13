#Q1. Pass or fail list
# Loop through the list and print each mark with Pass (40 or above) or Fail. At the end, print how many students passed.

marks = [78, 45, 92, 33, 67, 88]
passed=0
for i in marks:
    if i >= 40:
        print(i,'Pass')
        passed+=1
        
    else:
        print(i,'Fail')
print(passed,'students are passed')
        