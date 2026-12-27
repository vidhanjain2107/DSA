nums=list(map(int,input().split()))
freq=1
if len(nums)==0:
    print([])
else:
    for i in range(0,len(nums)-1):
        if nums[i]==nums[i+1]:
            freq+=1
        else:
            print(nums[i],freq)
            freq=1
print(nums[i],freq)