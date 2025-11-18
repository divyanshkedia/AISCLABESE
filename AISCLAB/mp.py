import numpy as np 

def activation(x):
    return 1 if x>=0 else 0

def mp_neuron(inputs,weights,threshold):
    total=np.dot(inputs,weights)
    return activation(total-threshold)

def AND(A,B):
    return mp_neuron(np.array([A,B]),np.array([1,1]),2)

# test AND gate
print("AND GATE IMPLEMENTATION")
for A in [0,1]:
    for B in [0,1]:
        print(f"{A} AND {B}={AND(A,B)}")


    
    