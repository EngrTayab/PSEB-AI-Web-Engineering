#Q9. Student report card  For each student, print the average (2 decimals) and Pass (60+) or Fail. At the end, print the topper.

students = [ {"name": "Ali",   "marks": [80, 75, 90]}, {"name": "Sara",  "marks": [95, 88, 92]}, {"name": "Ahmed", "marks": [55, 62, 48]}, ]


for student in students:
    name = student["name"]
    marks = student["marks"]
    total_marks = sum(marks)
    average_marks = total_marks / len(marks)
    topper_marks=0
    if average_marks <topper_marks:
        topper_marks+=average_marks
    else:
        topper_marks=average_marks
    print(topper_marks)
    if average_marks>= 60:
        print(f"{name}'s average marks: {average_marks:.2f} Pass ")
    else :
        
        print(f"{name}'s average marks: {average_marks:.2f} Fail ")
        
    
    