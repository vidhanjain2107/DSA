nums = list(map(int, input().split()))
is_palindrome = False

for i in range(len(nums)//2):
    if nums[i] != nums[-i-1]:
        break
else:
    is_palindrome = True

print(is_palindrome)