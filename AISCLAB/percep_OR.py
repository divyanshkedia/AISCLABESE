#EXP4
import numpy as np

# OR function training dataset (binary inputs, bipolar targets)
X = np.array([
    [1, 1],
    [1, 0],
    [0, 1],
    [0, 0]
])

T = np.array([1, 1, 1, -1])  # bipolar targets

# Initial weights and bias
w = np.array([0.0, 0.0])  # w1, w2
b = 0.0

eta = 1  # learning rate
theta = 0.2  # threshold

# Activation function with dead-zone
def activation(y_in):
    if y_in > theta:
        return 1
    elif y_in < -theta:
        return -1
    else:
        return 0

print("Initial weights:", w, "  Bias:", b)
print("-" * 50)

# Perceptron Training for 3 epochs
for epoch in range(1, 4):
    print(f"\nEpoch {epoch}")
    for i in range(len(X)):
        x = X[i]
        t = T[i]

        # Compute net input
        y_in = np.dot(w, x) + b

        # Activation
        y = activation(y_in)

        # Weight update rule
        if y != t:
            w = w + eta * t * x
            b = b + eta * t

        print(f"Input: {x}, Target: {t}, y_in={y_in:.2f}, Output={y}, Updated Weights={w}, Bias={b}")

print("\nFinal weights and bias after 3 epochs:")
print("w1 =", w[0])
print("w2 =", w[1])
print("b  =", b)
