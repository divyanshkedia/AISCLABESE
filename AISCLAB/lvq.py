import numpy as np

X=np.array([
    [0, 0, 1, 1],
    [1, 0, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 1]
]
)

# Initial weights (4 features x 2 clusters)
W = np.array([
    [0.2, 0.9],
    [0.4, 0.7],
    [0.6, 0.5],
    [0.8, 0.3]
])

W_class=np.array([1, 2])
y = np.array([1, 2, 1, 2])
alpha=0.25
num_clusters=2
def euclidean_distance(w,x):
    return np.sum((w-x)**2)

def update_winner(w, x, alpha, same_class):
    if same_class:
        return w + alpha*(x - w)     # move closer
    else:
        return w - alpha*(x - w)     # push away

for i, x in enumerate(X):
    print(f"\nInput: {x}, Class = {y[i]}")
    distances=[]

    for j in range(num_clusters):
        d=euclidean_distance(W[:,j],x)
        distances.append(d)
        print(f"  Distance to cluster {j+1}: {d:.4f}")

    winner = np.argmin(distances)
    correct = (W_class[winner] == y[i])
    W[:, winner] = update_winner(W[:, winner], x, alpha, correct)

