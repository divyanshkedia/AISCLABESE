import numpy as np

X = np.array([
    [0, 0, 0, 1],
    [1, 1, 0, 0],
    [0, 1, 1, 0]
], dtype=float)

W = np.array([
    [0, 0, 1, 1], 
    [1, 0, 0, 0]
], dtype=float)

t = np.array([1, 0, 0])

alpha = 0.1

for i, x in enumerate(X):
    d = np.sum((W - x)**2, axis=1)
    winner = np.argmin(d)
    target = t[i] 

    if winner == target:
        print(f"Input {i+1}: Match (Winner {winner} == Target {target}). Updating towards input.")
        W[winner] += alpha * (x - W[winner])
    else:
        print(f"Input {i+1}: Mismatch (Winner {winner} != Target {target}). Updating away from input.")
        W[winner] -= alpha * (x - W[winner])
        
    print(f"Updated Weights:\n{W}\n")

print("Final Weights:")
print(W)