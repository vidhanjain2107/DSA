nums=list(map(int,input().split()))
curr=1
maximum=1

for i in range(len(nums)-1):
    if nums[i]%2!=nums[i+1]%2:
        curr+=1
    else:
        curr=1
maximum=max(maximum,curr)
print(maximum)