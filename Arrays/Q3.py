nums=list(map(int,input().split()))
smallest=nums[0]
for i in range(len(nums)):
    if nums[i]<smallest:
        smallest=nums[i]
print(smallest)