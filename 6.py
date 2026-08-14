def replace_char(s):
    first = s[0]
    result = first

    for ch in s[1:]:
        if ch == first:
            result += '$'
        else:
            result += ch

    print("Updated string:", result)

text = input("Enter a string: ")
replace_char(text)