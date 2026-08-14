def recursive_sum(numbers):
    if not numbers:
        return 0
    else:
        return numbers[0] + recursive_sum(numbers[1:])


my_list = [10, 20, 30, 40, 50]
result = recursive_sum(my_list)

print(f"The list is: {my_list}")
print(f"The sum is: {result}")