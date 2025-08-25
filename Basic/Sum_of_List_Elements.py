#Input 5 numbers from the user into a list.
#Print the sum of all numbers.


#number1 = int(input("Enter your first favorite number: "))
#number2 = int(input("Enter your second favorite number: "))
#number3 = int(input("Enter your third favorite number: "))
#number4 = int(input("Enter your four favorite number: "))
#number5 = int(input("Enter your five favorite number: "))

#sumofnumber = [number1,number2,number3,number4,number5]
#print(f"sum of five numbers is:{sum(sumofnumber)}")



numbers = []

for i in range(1, 6):
    number = int(input(f"Enter your {i} favorite number: "))
    numbers.append(number)

print(f"Sum of five numbers is: {sum(numbers)}")
