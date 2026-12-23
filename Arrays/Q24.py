nums1=list(map(int,input().split()))
nums2=list(map(int,input().split()))
not_common=[]
for num in nums1:
    if num not in nums2:
        not_common.append(num)
print(not_common)