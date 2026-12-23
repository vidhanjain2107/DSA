nums=list(map(int,input().split()))
n=int(input())
count=0
for num in nums:
    if num==n:
        count+=1
print(count)