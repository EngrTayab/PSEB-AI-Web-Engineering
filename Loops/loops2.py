#How many positive numbers are in list 

numbers=[1,-2,3,-4,5,-6,7,-8,9,-10]
pos_count=0
neg_count=0

for i in numbers:
    if i>0:
        pos_count+=1
    else:
        neg_count+=1
        
print('postive counts:',pos_count)
print('negative counts:',neg_count)


#Print multiplication Table 
n=int(input('ENter a number for table'))
start_limit=int(input('Enter starting  number'))
end_limit=int(input('ENter end limit'))

if end_limit>start_limit:
    for i in range(start_limit,end_limit):
        if n>0:
            print(f'{n} * {i} = {n*i}')
        
        else:
            print('Table number must be greater than 0')
            break
else:
    print('Please enter end limit greater thaan start limit ')
    
    

