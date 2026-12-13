
sum_positive = 0
for _ in range(10):
    num = int(input("Enter a number: "))
    if num >= 0:
        sum_positive += num
print("Sum of positive numbers:", sum_positive)