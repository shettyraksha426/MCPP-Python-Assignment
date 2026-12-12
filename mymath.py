def factorial(n):
    if n<0:
        return"factorial is not defined"
    fact=1
    for i in range(1,n+1):
        fact=fact*i

    return fact
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
def reverse_number(n):
    return int(str(abs(n))[::-1])
    
