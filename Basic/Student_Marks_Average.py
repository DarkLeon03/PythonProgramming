marks = {}

try:
    count = int(input("How many subjects are there? "))

    for i in range(count):
        subject_name = input(f"Enter subject name: ")
        subject_mark = int(input(f"Enter marks for {subject_name}: "))
        marks[subject_name] = subject_mark

    # Total and average
    total = sum(marks.values())
    average = total / len(marks)

    print("\n--- Results ---")
    print("Marks:", marks)
    print(f"Total Marks = {total}")
    print(f"Average = {average:.2f}")

    # Pass/Fail
    if average >= 40:
        print("Result = Pass")
    else:
        print("Result = Fail")

    # Min and Max
    lowest_subject = min(marks, key=marks.get)
    highest_subject = max(marks, key=marks.get)
    print(f"Lowest: {lowest_subject} ({marks[lowest_subject]})")
    print(f"Highest: {highest_subject} ({marks[highest_subject]})")

except ValueError:
    print("Invalid input! Please enter numbers for marks.")
except ZeroDivisionError:
    print("You must enter at least one subject to calculate average.")
