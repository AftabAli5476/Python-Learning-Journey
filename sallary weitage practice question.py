salary=float(input("Please Enter Salary: "))
if salary>=100000:
    bonus=0.2
    salary+=bonus*salary
    print("Sallary After bonus is: ",salary)
elif salary>=50000:
    bonus=0.1
    salary+=bonus*salary
    print("Sallary After bonus is: ",salary)
else:
    bonus=0.05

    salary+=bonus*salary
    print("Salary After bonus is: " , salary)