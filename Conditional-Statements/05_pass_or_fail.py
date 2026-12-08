
# Program: Check whether a student has passed or failed

marks = float(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks. Enter marks between 0 and 100.")
elif marks >= 40:
    print("Congratulations! You have Passed.")
else:
    print("Sorry! You have Failed.")
