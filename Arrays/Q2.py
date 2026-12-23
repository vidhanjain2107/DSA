nums=list(map(int,input().split()))
largest=nums[0]
for i in range(len(nums)):
    if nums[i]>largest:
        largest=nums[i]
print(largest)

