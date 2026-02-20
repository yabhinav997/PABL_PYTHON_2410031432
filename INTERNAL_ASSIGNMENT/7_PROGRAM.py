arr = [10, 5, 4, 3, 48, 6, 2, 33, 53, 10]
k = 4

arr.sort()
print(arr[k-1])
# Experiment 7: Maximum Sum Subarray (Kadane's Algorithm) (In-Class)

print("Experiment 7: Maximum Sum Subarray")

arr = [2, 3, -8, 7, -1, 2, 3]

max_sum = arr[0]
current_sum = arr[0]

for i in range(1, len(arr)):
    current_sum = max(arr[i], current_sum + arr[i])
    max_sum = max(max_sum, current_sum)

print("Output:", max_sum)
