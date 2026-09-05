def check_vowel(ch):
    if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
        print("It is a Vowel")
    else:
        print("It is NOT a Vowel")

char = input("Enter a character: ")
check_vowel(char)