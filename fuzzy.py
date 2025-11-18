A = [1, 0.3, 0.5, 0.2]
B = [0.5, 0.4, 0.1, 1]

def union(a, b):
    return max(a, b)

def intersection(a, b):
    return min(a, b)

def complement(a):
    return round(1 - a, 2)

def difference(a, b):
    return intersection(a, complement(b))

def bounded_sum(a, b):
    return min(1, round(a + b, 2))

def bounded_diff(a, b):
    return max(0, round(a - b, 2))

def algebraic_sum(a, b):
    return round(a + b - a * b, 2)

def algebraic_prod(a, b):
    return round(a * b, 2)

print("Union:         ", [union(a, b) for a, b in zip(A, B)])
print("Intersection:  ", [intersection(a, b) for a, b in zip(A, B)])
print("Complement A:  ", [complement(a) for a in A])
print("Complement B:  ", [complement(b) for b in B])
print("Difference:    ", [difference(a, b) for a, b in zip(A, B)])
print("Bounded Sum:   ", [bounded_sum(a, b) for a, b in zip(A, B)])
print("Bounded Diff:  ", [bounded_diff(a, b) for a, b in zip(A, B)])
print("Algebraic Sum: ", [algebraic_sum(a, b) for a, b in zip(A, B)])
print("Algebraic Prod:", [algebraic_prod(a, b) for a, b in zip(A, B)])