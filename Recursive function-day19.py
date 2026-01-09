#recursiveS
def fact(n):
    if(n==0):
        return 1
    else:
        return n*(fact(n-1))
x=int(input("enter a value"))
print(fact(x))
#product of two numbers using functions
def product(a,b):
    return a*b
x=int(input("enter a value"))
y=int(input("enter b value"))
print(product(x,y))
