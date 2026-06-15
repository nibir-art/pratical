def is_prime(n):
    if n <= 1:
        return "not a prime"
    else:
        if (n%2==0):
            return "not a prime"
        i = 3
        while i * i <= n:
            if n % i == 0:
                return "not a prime"
            i += 2
    return "prime"
print(is_prime(7))
