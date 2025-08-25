# Print the multiplication table of any number (e.g., 7)
number = int(input("Enter the number you want a table for: "))

print(f"\nMultiplication Table of {number}:\n")
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
