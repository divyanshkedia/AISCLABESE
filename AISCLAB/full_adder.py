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

def FULL_ADDER(A,B,cin):
    xor1= XOR(A,B)
    SUM=XOR(xor1,cin)

    carry1= AND(A,B)
    carry2=AND(cin,xor1)
    cout=OR(carry1,carry2)

    return SUM,cout

print("FULL ADDER IMPLEMENTAION")
for A in [0,1]:
    for B in [0,1]:
        for cin in [0,1]:
            S,C= FULL_ADDER(A,B,cin)
            print(f"{A}, {B}, {cin} -> SUM={S}, CARRY={C}")





