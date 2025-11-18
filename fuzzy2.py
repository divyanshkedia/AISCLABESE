import numpy as np

P = np.array([0.1, 0.3, 0.7, 0.4, 0.2])
Q = np.array([0.1, 0.3, 0.3, 0.4, 0.5, 0.2])
T = np.array([0.1, 0.7, 0.3])

def cartesian_product (A, B):
    rows = len(A)
    cols = len(B)
    result = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            result[i, j] = min(A[i], B[j])
    return result

def max_min_composition(R, S):
    rows = R.shape[0]
    cols = S.shape[1]
    common = R.shape[1] 
    result = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            min_vals = []
            for k in range(common):
                min_vals.append(min(R[i, k], S[k, j]))
            result[i, j] = max(min_vals)
    return result

def max_product_composition(R, S):
    rows = R.shape[0]
    cols = S.shape[1]
    common = R.shape[1]
    result = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            prod_vals = []
            for k in range(common):
                prod_vals.append(R[i, k] * S[k, j])
            result[i, j] = max(prod_vals)
    return result

R = cartesian_product(P, Q)
print("--- (a) R = P x Q ---")
print(R)
print()

S = cartesian_product(Q, T)
print("--- (b) S = Q x T ---")
print(S)
print()

M_min = max_min_composition(R, S)
print("--- (c) Max-Min Composition (R o S) ---")
print(M_min)
print()

M_prod = max_product_composition(R, S)
print("--- (d) Max-Product Composition (R o S) ---")
print(M_prod)