#Q4: Find common elements of two lists using sets

L1 = [10, 45, 34, 2, 0, 11]
L2 = [20, 25, 11, 14, 45, 65]
common = list(set(L1) & set(L2))
print("Common elements:", common)
