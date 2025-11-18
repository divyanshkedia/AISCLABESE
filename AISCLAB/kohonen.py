"""
import numpy as np

# Input data (4 samples, each with 4 features)
X = np.array([
    [0, 0, 1, 1],
    [1, 0, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 1]
])

# Initial weights (4 features x 2 clusters)
W = np.array([
    [0.2, 0.9],
    [0.4, 0.7],
    [0.6, 0.5],
    [0.8, 0.3]
])

num_clusters = 2
alpha = 0.25

def euclidean_distance(w, x):
    return np.sum((w - x) ** 2)

def weight_update(w, x, alpha):
    return w + alpha * (x - w)

# Training
for idx, x in enumerate(X, start=1):
    print(f"\nIteration {idx}, Input x = {x}")

    distances = []
    for j in range(num_clusters):
        d = euclidean_distance(W[:, j], x)
        distances.append(d)
        print(f"  Distance to cluster {j+1}: {d:.4f}")

    winner = np.argmin(distances)
    print(f"  → Winner: Cluster {winner+1}")

    # Update the winner cluster weights
    W[:, winner] = weight_update(W[:, winner], x, alpha)
    print("  Updated Weights:\n", W)
"""

import numpy as np

X=np.array([
    [0,0,1,1],
    [1,0,0,0],
    [0,1,1,0],
    [0,0,0,1]
])

W=np.array([
    [0.2,0.9],
    [0.4,0.7],
    [0.6,0.5],
    [0.8,0.3]
])
num_clusters=2
alpha=0.5

def euclidean_distance(w,x):
    return np.sum((w-x)**2)

def weight_update(w,x,alpha):
    return w+alpha*(x-w)
for idx, x in enumerate(X,start=1):
    print(f"\nIteration {idx}, Input x = {x}")

    distances=[]
    for j in range(num_clusters):
        d=euclidean_distance(W[:,j],x)
        distances.append(d)
        print(f"  Distance to cluster {j+1}: {d:.4f}")

    winner = np.argmin(distances)
    print(f"  → Winner: Cluster {winner+1}")

    # Update the winner cluster weights
    W[:, winner] = weight_update(W[:, winner], x, alpha)
    print("  Updated Weights:\n", W)

