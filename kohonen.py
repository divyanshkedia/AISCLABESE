import numpy as np

X = np.array ([0.6, 0.6])

W = np.array ([
    [0.3, 0.5],
    [0.2, 0.6],
    [0.1, 0.7],
    [0.8, 0.9],
    [0.4, 0.2]
])

alpha = 0.1

for x in X:
    d = np.sum ((x - W)**2, axis = 1)
    winner = np.argmin (d)
    W[winner] += alpha * (x - W[winner])

print (W)