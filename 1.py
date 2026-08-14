def fibonacci(n):
    first = 0
    second = 1

    print("Fibonacci Series:")

    for i in range(n):
        print(first, end=" ")
        
        next_number = first + second
        first = second
        second = next_number

num = int(input("Enter how many terms you want: "))

fibonacci(num)