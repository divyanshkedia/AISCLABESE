import numpy as np

# Training patterns
X = np.array([[1, -1], [-1, 1]])
Y = np.array([[1, -1], [1, 1]])

# Train BAM weights (Hebbian)
W = sum(np.outer(x, y) for x, y in zip(X, Y))

# Test recall
for x in X:
    y_out = np.sign(x @ W)      # Forward recall
    x_rec = np.sign(W @ y_out)  # Backward recall
    print(f"Input: {x}, Output: {y_out}, Recalled Input: {x_rec}")
