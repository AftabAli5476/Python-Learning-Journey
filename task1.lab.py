marks=float(input("Enter student marks: "))
if marks>=85:
   grade='A+'
elif marks>=80 and  marks<85:
   grade= 'A-'
elif  marks>=75 and marks<80:
   grade='B+'
      
elif  marks>=70 and marks<75:
   grade='B-'
      
elif  marks>=65 and marks<70:
   grade='C+'
      
elif  marks>=60 and marks<65:
   grade='C-'
      
elif  marks>=55 and marks<60:
   grade='D+'
      
elif  marks>=50 and marks<55:
   grade='D-'
else:   
   grade='F'

if grade=='F':
  result='Fail' 
else:
  result='pass'

  print("Result: ",result)
  print("Grade: ",grade) 



      