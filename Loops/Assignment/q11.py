#Q11. Simple ATM Start with balance = 10000 and an empty list history = []. Use while True with the options Deposit, Withdraw, Check balance and Exit. Don’t allow a withdrawal bigger than the balance; print “Insufficient balance” Save every deposit and withdrawal in history On Exit, print the whole history, then break

balance=1000
history=[]

while True:
    choice= input('Enter Your choice :')
    if choice == 'Deposit':
        deposit_amount=int(input('ENter deposited amount '))
        balance+=deposit_amount
        history.append(f"Deposited: {deposit_amount}") 
        print(f"New Balance: {balance}")
    elif choice == 'Withdraw':
        withdraw_amount=int(input('ENter withdraw amount'))     
        if withdraw_amount >balance:
            print('Insufficient Balance')
            break
        else:
            balance-=withdraw_amount
            history.append(f"Withdrew: {withdraw_amount}")  # 
            print(f"New Balance: {balance}")
    elif choice == 'checkbalance':
        print(f"New Balance: {balance}")    
    elif choice =='Exit':
        for i in history:
            print(i)
        print(f"Final Balance: {balance}")
        break
    else:
        print("Invalid choice. Please enter Deposit, Withdraw, or Exit checkbalance.")
        
        
        