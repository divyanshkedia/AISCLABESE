# MP Neuron function
def mp_neuron(inputs, weights, threshold):
    total = sum(i*w for i,w in zip(inputs, weights))
    return 1 if total >= threshold else 0

# XOR using MP neurons
def xor_gate(a, b):
    # XOR = (a OR b) AND NOT(a AND b)
    or_out = mp_neuron([a,b], [1,1], 1)
    and_out = mp_neuron([a,b], [1,1], 2)
    not_and = 1 - and_out
    return mp_neuron([or_out, not_and], [1,1], 2)

# Half-Adder
def half_adder(a, b):
    sum_ = xor_gate(a,b)
    carry = mp_neuron([a,b],[1,1],2)
    return sum_, carry

# Full-Adder
def full_adder(a, b, cin):
    sum_ = xor_gate(xor_gate(a,b), cin)
    carry = mp_neuron([a,b,cin], [1,1,1], 2)  # fires if 2 or more inputs are 1
    return sum_, carry

# Test 2-input gates & Half-Adder
inputs2 = [(0,0),(0,1),(1,0),(1,1)]
print("2-input gates & Half-Adder:")
for a,b in inputs2:
    print(f"Input: {a,b}, AND:{mp_neuron([a,b],[1,1],2)}, OR:{mp_neuron([a,b],[1,1],1)}, XOR:{xor_gate(a,b)}, Half-Adder(Sum,Carry):{half_adder(a,b)}")

# Test Full-Adder
inputs3 = [(a,b,c) for a in [0,1] for b in [0,1] for c in [0,1]]
print("\nFull-Adder:")
for a,b,c in inputs3:
    print(f"Input: {a,b,c}, Sum,Carry: {full_adder(a,b,c)}")
