# Experiment 6: Rotate Array by One Position (In-Class)

print("Experiment 6: Rotate Array by One Position")

arr = [1, 2, 3, 4, 5]

last = arr.pop()
arr.insert(0, last)

print("Output:", arr)
