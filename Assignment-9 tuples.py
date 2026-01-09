#ASSIGNMENT-8

#Q1: Product of 5 numbers using function

def product_of_numbers(n):
    prod = 1
    for i in range(1, n+1):
        prod *= i
    return prod

print("Product of 5 numbers:", product_of_numbers(5))
