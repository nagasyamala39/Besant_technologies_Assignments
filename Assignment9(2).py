#assignment 9
#Q2: Maximum and minimum of 3 numbers using function

def max_min(a, b, c):
    maximum = max(a, b, c)
    minimum = min(a, b, c)
    return maximum, minimum

max_val, min_val = max_min(10, 25, 5)
print("Maximum:", max_val)
print("Minimum:", min_val)
