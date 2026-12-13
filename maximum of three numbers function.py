def find_max(a,b,c):
    if a>b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
    #input from user 
a=int(input("Please enter first number: "))
b=int(input("Please enter second number: "))
c=int(input("Please enter third number: "))
    # fuction calling
print("Maximum number is: ",find_max(a,b,c))    

