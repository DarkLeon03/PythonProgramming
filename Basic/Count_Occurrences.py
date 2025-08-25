#Input a list of numbers.
#Ask the user for a number.
#Print how many times it occurs in the list.

# Input a list of numbers.
num_list = []
for i in range(1, 10):
    numbers = int(input(f"Enter your {i} number: "))
    num_list.append(numbers)

# Show the full list
print(f"List is: {num_list}")

# Ask the user for a number to count
user_input = int(input("Which number do you want to count: "))

# Print how many times it occurs
print(f"The number {user_input} occurs {num_list.count(user_input)} time(s) in the list.")
