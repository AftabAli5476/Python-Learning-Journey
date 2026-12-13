a=50
b=100
if a>b:
    print("A is greater then b")
elif a<b:
    print("A is not greater then b")

    age=18
    if age>=18:
        print("you are eligile for voting")
        print("you are adult")
        print("you are elligible for id card")
    elif age<=18:
        print("you cant votr")
    condition=True
    if condition:
        print("Yes condition is true")
    elif False :
        print("NO condition is not true")        
    student_Name=input("Please enter student name")
    print("Please enter marks of englih , physics and urdu")
    eng=float(input("Enter english marks"))
    urdu=float(input("enter urdu marks"))
    phy=float(input("enter physics marks"))

    total_Marks=eng+urdu+phy

    average=total_Marks/3
    percentage=(total_Marks)/300*100
    print("percentage is ",percentage,"%")
    print("Average is ",average)  
    
    if percentage>=85:
            print("Grade 'A+' ")
    elif percentage>=70 and percentage<=85:
         print ("grage 'B+'")
    elif percentage>=50 and percentage<=70:
        print("Grade 'C+'")
    
    else:
        print("Grade 'D'")    
        print(student_Name,": is Fail ")   

        print("Here is a Day prediction Code ")
    day = int(input("Enter Number from 1 to 7 to preedict day ") )
    if day==1:
            print("Monday")
    elif day==2:
            print("Tuesday")
    elif day==3:
            print("Wednesday")    
    elif day==4:
            print("Thursday")
    elif day==5:
            print("Frday")
    elif day==6:
            print("Saturday")
    elif day==7:
            print("Sunday")   
    else:
            print("Error You enter wrong input") 

            
               


                         