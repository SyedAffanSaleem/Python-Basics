def reverse_part(lst, start, end):
    lst[start:end+1] = lst[start:end+1][::-1]
    return lst

lst = list(map(int, input("Enter elements separated by space: ").split()))
start = int(input("Enter starting index: "))
end = int(input("Enter ending index: "))

result = reverse_part(lst, start, end)

print("Updated List:", result)