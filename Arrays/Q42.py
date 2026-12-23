nums=list(map(int,input().split()))
Leaders=[]
not_leaders=[]
for i in range(0,len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]<nums[j]:
            break
    else:
        Leaders.append(nums[i])
        i+=1
        j+=1
print(Leaders)

nums=list(map(int,input().split()))
if len(nums)==0:
    print([])
else:
    Max_right=nums[-1]
    Leaders=[Max_right]

    for i in range(len(nums)-2,-1,-1):
        if nums[i]>Max_right:
            Leaders.append(nums[i])
            Max_right=nums[i]
    Leaders.reverse()
    print(Leaders)