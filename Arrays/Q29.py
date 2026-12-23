nums=list(map(int,input().split()))
sum=0
for i in range(0,len(nums),2):
    sum+=nums[i]
print(sum)