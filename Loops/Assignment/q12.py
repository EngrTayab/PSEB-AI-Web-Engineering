# Q12. Password checker (bonus) Keep asking for a password until it is strong: at least 8 characters Page 3 of 4Python Assignment: Loops, Conditions & Collections at least one digit at least one capital letter Loop over the characters with .isdigit() and .isupper(), and use True/False flags.

while True:
    password = input("Enter 8 digit Characters:")

    if len(password) < 8:
        print("Please Enter at least 8 characters! This is too short Try again ")
    elif not any(char.isdigit() for char in password ):  
        print("Password must include atleast one digit")
    elif not any(char.isupper() for char in password):
        print('Password must include atleat one uppercase This is weak')
    else:
       print("Password Accepted",password)
       break
