nums=list(map(int,input().split()))
closest=nums[0]
for num in nums:
    if abs(num)<abs(closest):
        closest=num
print(closest)