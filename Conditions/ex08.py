#Exercise 8: Character type Take one character and print whether it is a Vowel, Consonant, Digit or Special character. Hint: .isdigit(), .isalpha(), and .lower() in "aeiou".

ch = input("Enter a single character: ")

if len(ch) != 1:
    print("Please enter exactly one character.")
elif ch.isalpha():
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
elif ch.isdigit():
    print("Digit")
else:
    print("Special character")
