import numpy as np

# Activation Function (bipolar)
def activation(y_in):
    return 1 if y_in >= 0 else -1

# MP-Neuron (Perceptron with learnable weights)
def mp_neuron_train(X, T, lr=1, epochs=3):
    w = np.array([0.0, 0.0])   # weights
    b = 0.0                    # bias

    print(f"Initial Weights: {w}, Bias: {b}")

    for epoch in range(1, epochs+1):
        print(f"\n--- Epoch {epoch} ---")

        for i in range(len(X)):
            x = X[i]
            t = T[i]

            y_in = np.dot(x, w) + b
            y = activation(y_in)

            if y != t:
                w = w + lr * t * x
                b = b + lr * t

            print(f"Input: {x}, Target: {t}, y_in={y_in:.2f}, Output={y}, Updated w={w}, b={b}")

    return w, b

# -----------------------------------------
# Testing the trained perceptron
# -----------------------------------------
def mp_neuron_test(X, w, b):
    print("\nTesting Final Weights")
    for x in X:
        y_in = np.dot(x, w) + b
        y = activation(y_in)
        print(f"Input {x} → Output {y}")

# -----------------------------------------
# Training Data (OR Gate in bipolar)
# -----------------------------------------
X = np.array([[1,1],[1,0],[0,1],[0,0]])
T = np.array([1,1,1,-1])  # OR in bipolar form

# Train perceptron
w_final, b_final = mp_neuron_train(X, T)

# Test perceptron
mp_neuron_test(X, w_final, b_final)
