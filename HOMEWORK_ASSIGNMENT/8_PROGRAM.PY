# Experiment 8: Search Insert Position (Take-Home)

print("Experiment 8: Search Insert Position")

nums = [1, 3, 5, 6]
target = 5

low = 0
high = len(nums) - 1

while low <= high:
    mid = (low + high) // 2
    if nums[mid] == target:
        print("Output:", mid)
        break
    elif nums[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Output:", low)
