nums=list(map(int,input().split()))

for num in nums:
    freq=0
    for x in nums:
        if num==x:
            freq+=1
    print(num,freq)