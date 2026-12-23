nums=list(map(int,input().split()))
n=int(input())

for i in range(len(nums)-1,-1,-1):
    if nums[i]==n:
        print(i)
        break
else:
    print(-1)