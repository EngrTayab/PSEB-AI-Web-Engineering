#Q5. Grade report from a dictionary  Loop through it with .items() and print each name with a grade: A (80+), B (70–79), C (6069), F (below 60). Then print the class average.

students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}
average=0
for i in students:
    if students[i]>80 :
        print(i,students[i],'A')
    elif 70 <= students[i] < 80:
        print(i,students[i],'B')
    elif 60 <= students[i] < 70:
        print(i,students[i],'C')
    elif  students[i] < 60:
        print(i,students[i],'F')
    
        
   
average=students[i]/5
average+=1  
print('Average',average)