nums=list(map(int,input().split()))
new_nums=[]

for num in nums:
    new_nums.append(nums[-1])
    for i in range(1,len(nums),1):
        new_nums.append(i)
    break
print(new_nums)
