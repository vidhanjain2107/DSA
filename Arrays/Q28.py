nums=list(map(int,input().split()))
avg=sum(nums)/len(nums)
count=0

for num in nums:
    if num>avg:
        count+=1
print(count)