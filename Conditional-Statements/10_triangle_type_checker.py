
# Program: Identify the type of triangle

side1 = float(input("Enter the first side: "))
side2 = float(input("Enter the second side: "))
side3 = float(input("Enter the third side: "))

if side1 <= 0 or side2 <= 0 or side3 <= 0:
    print("Invalid triangle sides.")
elif (side1 + side2 <= side3 or
      side1 + side3 <= side2 or
      side2 + side3 <= side1):
    print("These sides cannot form a triangle.")
elif side1 == side2 == side3:
    print("The triangle is Equilateral.")
elif side1 == side2 or side2 == side3 or side1 == side3:
    print("The triangle is Isosceles.")
else:
    print("The triangle is Scalene.")
