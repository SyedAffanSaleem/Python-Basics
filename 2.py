def check_triangle(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        if a == b and b == c:
            print("It is an Equilateral Triangle")
        elif a == b or b == c or a == c:
            print("It is an Isosceles Triangle")
        else:
            print("It is a Scalene Triangle")
    else:
        print("Not a valid triangle")

side1 = int(input("Enter side 1: "))
side2 = int(input("Enter side 2: "))
side3 = int(input("Enter side 3: "))

check_triangle(side1, side2, side3)