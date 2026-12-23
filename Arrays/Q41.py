nums=list(map(int,input().split()))
D=int(input())

if len(nums)==0:
    print([])
else:
    D=D%len(nums)
    Temp=nums[:D]
    new=nums[D:]+Temp
    print(new)

