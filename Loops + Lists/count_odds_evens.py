#Count odd & even numbers
numbers = [1, 4, 7, 10, 15, 22, 33, 40, 10]

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Even numbers: {even_count}")
print(f"Odd numbers: {odd_count}")
