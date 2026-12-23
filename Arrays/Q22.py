num1=list(map(int,input().split()))
num2=list(map(int,input().split()))
for num in num2:
    num1.extend(num2)
    break
print(num1)