import numpy as np

# training phase is till the weight matrix

def activation(y_in):
    return np.where(0,1,-1)

X=np.array([-1,1,1,1]).reshape(4,1)

W=X @ X.T
np.fill_diagonal(W, 0)

print("Weight matrix W:\n", W, "\n")

# now testing
def test_network(test_x):
    test_x=np.array(test_x).reshape(4,1)
    y_in=W @ test_x
    y=activation(y_in)
    return y_in.flatten(),y.flatten()

tests={
    "Original Input": [-1,1,1,1],
    "One Missing(Case 1)": [0,1,1,1],
    "One Missing(Case 2)": [-1,1,0,1],
    "One Mistake": [-1,-1,1,1],
    "Two Missing": [0,0,1,1],
    "Two mistake": [-1,-1,-1,1]

}

for name,vector in tests.items():
    y_in,y=test_network(vector)
    print(f"\n{name}: {vector}")
    print("Net input =", y_in)
    print("Output    =", y)
    if(y==X):
        print("Answer matches")
    else:
        print("Answer does not match")