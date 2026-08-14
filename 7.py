def find_longest_word(words):
    longest = words[0]   

    for word in words:
        if len(word) > len(longest):
            longest = word

    print("Longest word is:", longest)


words = input("Enter words separated by space: ").split()

find_longest_word(words)