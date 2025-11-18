import numpy as np

def step (x):
    if x > 0.2:
        return 1
    elif (x > -0.2):
        return 0
    else:
        return -1
    
X = np.array ([
[1, 1, 1, 1],
[-1, 1, -1, -1],
[1, 1, 1, -1],
[1, -1, -1, 1]
])

y = np.array ([1, 1, -1, -1])

weights = np.zeros (4)
bias = 0
lr = 1

for epoch in range (3):
    for i in range (len (X)):
        x_i = X[i]
        target = y[i]
        output = step (np.dot (x_i, weights) + bias)
        if (target != output):
            weights += lr * target * x_i
            bias += lr * target

print ("Final weights: ", weights)
print ("Final bias:", bias)

