nums=list(map(int,input().split()))
even=[]
odd=[]

for num in nums:
    if num%2==0:
        even.append(num)
    else:
        odd.append(num)
difference=sum(even)-sum(odd)
print(difference)