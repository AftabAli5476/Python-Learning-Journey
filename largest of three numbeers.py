
a = int(input("Please enter first number: "))
b = int(input("Please enter second number: "))
c = int(input("Please enter third number: "))

if a == b == c:
    print("There is a tie for the largest value.")
elif a == b and a > c:
    print("There is a tie for the largest value.")
elif a == c and a > b:
    print("There is a tie for the largest value.")
elif b == c and b > a:
    print("There is a tie for the largest value.")
elif a > b and a > c:
    print("First number is the largest.")
elif b > a and b > c:
    print("Second number is the largest.")
else:
    print("Third number is the largest.")