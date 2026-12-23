nums=list(map(int,input().split()))
largest=[0]
second_largest=None

for num in nums:
    if num>largest:
        second_largest=largest
        largest=num
    elif num!= largest:
        if second_largest is None or num>second_largest:
            second_largest=num
print(second_largest)