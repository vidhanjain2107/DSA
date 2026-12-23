nums=list(map(int,input().split()))
seen=[]
for num in nums:
    freq=0
    for x in nums:
        if num==x:
            freq+=1
    if freq==1:
        seen.append(num)
print(seen)