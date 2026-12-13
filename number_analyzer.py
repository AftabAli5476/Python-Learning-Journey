
num = int(input("Enter an integer: "))

if num>=0:
    print("Number is positive")
    if num%2==0:
        print("Number is even.")
        print("This is a positive even number")
    else:
        print("number is odd") 
elif num<0:
    print("Number is negative")  
    if num % 2 == 0:
        print("The number is even.")  
    else:
        print("The number is odd.")
else:
    print("The number is zero.")
    if num % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")       
