nums=list(map(int,input().split()))

for i in range(0,len(nums)//2):
    j=len(nums)-1-i
    nums[i],nums[j]=nums[j],nums[i]
    
       
print(nums)