# Experiment 4: Union of Two Arrays (Take-Home)

print("Experiment 4: Union of Two Arrays")

a = [1, 2, 3, 2, 1]
b = [3, 2, 2, 3, 3, 2]

union = list(set(a + b))

print("Output:", sorted(union))
