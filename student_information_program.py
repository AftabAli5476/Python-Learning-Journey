name=input("Please enter student name: ")
age=int(input("Please enter student age: "))
cgpa=float(input("Please enter student cgpa: "))

age_after_5_years=age+5
cgpa_is_greater=cgpa>3.0

print("-----Student Informations------")

print("Student name is: ",name)
print("Student age after 5 years is: ",age_after_5_years)
if cgpa>=3.0:
    print("Greater then 3.0: ",cgpa_is_greater)
else:    
    print("Greater then 3.0: ",cgpa_is_greater)
    

