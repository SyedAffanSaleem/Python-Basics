def check_palindrome(lst):
    reversed_list = lst[::-1]
    
    if lst == reversed_list:
        print("The list is a Palindrome")
    else:
        print("The list is NOT a Palindrome")


lst = list(map(int, input("Enter elements separated by space: ").split()))

check_palindrome(lst)