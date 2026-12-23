nums=list(map(int,input().split()))
new_nums=[]
for num in nums:
    if num not in new_nums:
        new_nums.append(num)
     
print(new_nums)