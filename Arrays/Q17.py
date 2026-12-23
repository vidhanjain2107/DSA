nums=list(map(int,input().split()))
nums.sort()
print(nums)
smallest=nums[0]
second_smallest=[]
for i in range(1,len(nums)):
    if nums[i]!=smallest:
        second_smallest=nums[i]
        break
print(second_smallest)