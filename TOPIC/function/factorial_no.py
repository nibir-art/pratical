def factorial(n):
    if n < 0:
        print("Enter number other than zero")
    if n <= 1:
        return 1    
    return n * factorial(n - 1) 

print(factorial(4))
print(factorial)