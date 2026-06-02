def even_or_odd(n):

    if n % 2 == 0:
        return "Even"

    else:
        return "Odd"
print(even_or_odd(4))
 
def largest(a,b):
    if a > b:
        print("a is greater than b")
        return"a is greater than b"
    else:
        return"b is greater than a"
print(largest(1,2))

def multiplication(n):
    for i in range(10):
        result = n * i
        print(n, "x", i, "=", result)

multiplication(3)

def sum_number(a,b):
    result=0
    for i in range(b):
        result+=a
    return result
print(sum_number(1,2))
print(sum_number(3,4))

#factorial
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
print(factorial(5))


