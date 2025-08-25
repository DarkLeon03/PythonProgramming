#Ask the user to enter 5 favorite colors.
#Store them in a list.
#Print the first and last color.
color1 = input("Enter your first favorite color: ")
color2 = input("Enter your second favorite color: ")
color3 = input("Enter your third favorite color: ")
color4 = input("Enter your fourth favorite color: ")
color5 = input("Enter your fifth favorite color: ")

colors = [color1, color2 ,color3, color4, color5]
print(f"First color is {colors[0]} and last color is {colors[-1]}")