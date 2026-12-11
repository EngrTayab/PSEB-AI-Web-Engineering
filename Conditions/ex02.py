#Exercise 2: Voting eligibility Take a person’s age. At 18 or above, print “Eligible to vote”. Otherwise, print how many years are left.
persons_age=int(input('Enter persons age:'))

if persons_age>18:
    print('Eligible to vote')
else:
    calculate_age=18-persons_age
    print(f"Not eligible wait {calculate_age} more years ")    