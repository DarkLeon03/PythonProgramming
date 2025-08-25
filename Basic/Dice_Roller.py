#Import Python’s random module → import random.
#Ask the user if they want to roll the dice (press Enter or type "roll").
#Use random.randint(1, 6) to generate a number between 1 and 6.
#Print the dice value.
#Keep asking until the user types "exit" to stop.


import random

while True:
    user_input = input("Press Enter to roll the dice or type 'exit' to quit: ").strip().lower()

    if user_input == "exit":
        print("Exiting the program. Goodbye!")
        break
    elif user_input == "" or user_input == "roll":
        dice_value = random.randint(1, 6)
        print(f"🎲 You rolled a {dice_value}!")
    else:
        print("Invalid input. Please press Enter, type 'roll', or 'exit'.")