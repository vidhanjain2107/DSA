nums=list(map(int,input().split()))
n=int(input())
for i in range(len(nums)):
    if nums[i]==n:
        break
print(i)