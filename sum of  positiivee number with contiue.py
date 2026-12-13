print("Enter 10 numbers: ")
sum=0
for i in range(1,11):
    num=int(input())
    if num<0:
        continue
    else:
        sum+=num
print("Total sum is: ",sum)           
    
    