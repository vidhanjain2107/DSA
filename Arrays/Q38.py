nums=list(map(int,input().split()))
Max_difference=None

for i in range(len(nums)):
    for j in range(1,len(nums)):
        if nums[j]<nums[i]:
            difference=nums[j]-nums[i]
            
            if Max_difference is None or difference >Max_difference:
                Max_difference=difference
print(Max_difference)






