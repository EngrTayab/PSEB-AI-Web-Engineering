#Exercise 7: Shop discount Take the bill amount and print the discount and the final amount.

bill_amount=int(input('Enter total bill amount:'))
discount=0
after_discount=0
if bill_amount>=5000:
    discount=(bill_amount*10)/100
    after_discount = bill_amount - discount
    print(f"discount {discount} pay {after_discount} ")
elif bill_amount>=2000 and bill_amount<=4000:
    discount=(bill_amount*5)/100
    after_discount=bill_amount-discount
    print(f"discount {discount} pay {after_discount} ")
elif bill_amount<2000:
    discount=0
    
else:
    print('Enter valid numbers ')

if discount==0:
    print(print(f"Your total bill is {bill_amount} discount {discount} pay {bill_amount} "))
else:
    print(f"Your total bill is {bill_amount} discount {discount} pay {after_discount} ")
    
