nums = list(map(int, input().split()))

new_nums = []

for i in range(len(nums)-1, -1, -1):
    new_nums.append(nums[i])

print(new_nums)