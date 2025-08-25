#Input a list with duplicate numbers.
#Print a new list without duplicates.

# Input a list with duplicate numbers
my_list = []
for i in range (1 , 10):
    numbers = int(input(f"Enter number {i} : "))
    my_list.append(numbers)

# Create a new list without duplicates
unique_list = []
for num in my_list:
    if num not in unique_list:
        unique_list.append(num)

duplicates = []
for num in my_list:
    if my_list.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print(f"my list is {my_list}")
print(f"uniques numbers are{unique_list}")
print(f"duplicates number is{duplicates}")

