#Find largest & smallest
list = []
for i in range (1 , 6):
    number = int(input(f"Enter your {i} number: "))
    list.append(number)

print(f"your smallest number is: {min(list)}")
print(f"your largest number is: {max(list)}")