num1=list(map(int,input().split()))
num2=[]
zero_count=0

for num in num1:
    if num==0:
        zero_count+=1
    else:
        num2.append(num)
num2.extend([0]*zero_count)
print(num2)