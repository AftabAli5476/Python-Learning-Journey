def check_even_odd(num):
    if num%2==0:
        return("Even number")
    else:
        return("Odd number")  

a=int(input("please enter any number: "))
print(check_even_odd(a))
