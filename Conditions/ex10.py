#Exercise 10: Mobile package Take the balance and the package price. If the balance is enough, print “Package activated” and the remaining balance. Otherwise, print how much more is needed.

balance=int(input('Enter balance:'))
package_price=int(input('Enter Package Price:'))
if balance>=package_price:
    print("Package is activated")
else:
    check=package_price-balance
    print(f'Insufficient balance need {check}rs more')