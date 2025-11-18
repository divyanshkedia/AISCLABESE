import numpy as np

def activation(x):
    return 1 if x>=0 else 0

def mp_neuron(inputs,weights,threshold):
    total=np.dot(inputs,weights)
    return activation(total-threshold)

def AND(A,B):
    return mp_neuron(np.array([A,B]),np.array([1,1]),2)

def OR(A,B):
    return mp_neuron(np.array([A,B]),np.array([1,1]),1)

def NAND(A,B):
    return mp_neuron(np.array([A,B]),np.array([-1,-1]),-1)

def XOR(A,B):
    return AND(OR(A,B),NAND(A,B))

def HALF_ADDER(A,B):
    SUM=XOR(A,B)
    CARRY=AND(A,B)
    return SUM,CARRY

print("HALF ADDER IMPLEMENTATION")
for A in [0,1]:
    for B in [0,1]:
            S,C=HALF_ADDER(A,B)
            print(f"{A}, {B} -> SUM={S}, CARRY={C}")
