# Global  Variables has scope all all over the code
x="Awesome"
def print_Function():
    print("Python is " + x)  # awesome
print_Function()

# local variables 
def myfun():
    x="fantastic"
    print("Python is " + x) # fantastic
myfun()    
print("Python is "+ x) # awesome

# to acces global variables out of the function we use global keyword inside the declaration of variable

def my_fun():
    global a
    a="Amazing"
    print("Python is ",a) # amazing 
my_fun()
print("Python is "+a) # amazing


