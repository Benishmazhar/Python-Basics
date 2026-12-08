
# Program: Calculate a student's grade based on marks

marks = float(input("Enter your marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks. Please enter between 0 and 100.")
elif marks >= 90:
    print("Your Grade is A.")
elif marks >= 80:
    print("Your Grade is B.")
elif marks >= 70:
    print("Your Grade is C.")
elif marks >= 60:
    print("Your Grade is D.")
else:
    print("Your Grade is F.")
