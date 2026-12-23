num1=list(map(int,input().split()))
num2=list(map(int,input().split()))
common=[]
for i in range(len(num1)):
    for j in range(len(num2)):
        if num1[i]==num2[j]:
            common.append(num1[i])
print(common)

        
   
    