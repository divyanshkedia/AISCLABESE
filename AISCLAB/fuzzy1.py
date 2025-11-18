#exp8

import numpy as np

# Universe points
x_vals = np.array([0.64, 0.645, 0.65, 0.655, 0.66])

# Membership values from the problem
A = np.array([0, 1, 0.5, 0, 0])      # μ_A(x)
B = np.array([0, 0.25, 1, 0.5, 0])   # μ_B(x)

# (a) A ∪ B  = max(A, B)
A_union_B = np.maximum(A, B)

# (b) A ∩ B  = min(A, B)
A_inter_B = np.minimum(A, B)

# (c) complement of A
A_comp = 1 - A

# (d) complement of B
B_comp = 1 - B

# (e) Ā ∪ B̄ = max(A_comp, B_comp)
Acomp_union_Bcomp = np.maximum(A_comp, B_comp)

# (f) Ā ∩ B̄ = min(A_comp, B_comp)
Acomp_inter_Bcomp = np.minimum(A_comp, B_comp)

# ----------------------------
# PRINT RESULTS
# ----------------------------
print("x-values:      ", x_vals)
print("μA(x):         ", A)
print("μB(x):         ", B)

print("\n(a) A ∪ B      =", A_union_B)
print("(b) A ∩ B      =", A_inter_B)
print("(c) Ā         =", A_comp)
print("(d) B̄         =", B_comp)
print("(e) Ā ∪ B̄    =", Acomp_union_Bcomp)
print("(f) Ā ∩ B̄    =", Acomp_inter_Bcomp)
