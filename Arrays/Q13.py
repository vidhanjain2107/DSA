n=int(input())
nums=list(map(int,input().split()))
new_num1=[]
new_num2=[]
for num in nums:
    if num>0:
        new_num1.append(num)
    else:
        new_num2.append(num)
print(new_num1)
print(new_num2)