#Factorial of a number using a loop.

# Take input from the user
n = int(input("Enter a number: "))

# Initialize the factorial result
factorial = 1

# Loop to compute factorial
for i in range(1, n + 1):
    factorial *= i

# Print the result
print(f"The factorial of {n} is {factorial}")
