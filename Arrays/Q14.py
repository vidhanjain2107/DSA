nums = list(map(int, input().split()))

largest = nums[0]
smallest = nums[0]

for num in nums:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

difference = largest - smallest

print(difference)