#Reverse a list (without .reverse() or slicing)


numbers = [1, 2, 3, 4, 5]
reverse_number = []

for i in range(len(numbers) -1 , -1 , -1):
    reverse_number.append(numbers[i])

print(f"{reverse_number}")