nums=list(map(int,input().split()))
i=0
j=1
while j<len(nums):
    if nums[i]!=nums[j]:
        i+=1
        nums[i]=nums[j]
    j+=1
print(nums[:i+1])