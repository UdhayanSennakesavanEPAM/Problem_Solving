nums = [10, 5, 12, 3, 55, 4, 11, 2]
nums.sort()
count = 1
max_count = 0

for i in range(1, len(nums)):
    if nums[i] == nums[i - 1] + 1:
        count += 1
    else: 
        max_count = max(max_count, count)
        count = 1

max_count = max(max_count, count)

print(max_count)