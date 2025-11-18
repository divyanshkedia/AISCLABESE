import numpy as np

# Sigmoid functions
def sigmoid(x):
    return 1 / (1 + np.exp(-x))
def sigmoid_derivative(y):
    return y * (1 - y)

# XOR training data
X = np.array([[0,0],[0,1],[1,0],[1,1]])
T = np.array([[0],[1],[1],[0]])

# Initialize weights
np.random.seed(0)
W1 = np.random.randn(2,2)*0.5
b1 = np.zeros(2)
W2 = np.random.randn(2,1)*0.5
b2 = np.zeros(1)
lr = 0.5
epochs = 5000

# Training (per-sample update)
for _ in range(epochs):
    for x, t in zip(X, T):
        # Forward pass
        h = sigmoid(np.dot(x, W1) + b1)
        y = sigmoid(np.dot(h, W2) + b2)
        
        # Backward pass
        e = t - y
        dY = e * sigmoid_derivative(y)
        dH = np.dot(dY, W2.T) * sigmoid_derivative(h)
        
        # Update weights
        W2 += np.outer(h, dY) * lr
        b2 += dY * lr
        W1 += np.outer(x, dH) * lr
        b1 += dH * lr

# Test after training
for x in X:
    h = sigmoid(np.dot(x, W1) + b1)
    y = sigmoid(np.dot(h, W2) + b2)
    print(f"Input: {x}, Output: {np.round(y,2)}")
