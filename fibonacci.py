def fibonacci(n):
    if n < 1:
        return None  # Fibonacci is not defined for zero or negative numbers
    if n < 3:
        return 1
    fib1, fib2 = 1, 1
    for i in range(3, n + 1):
        fib1, fib2 = fib2, fib1 + fib2
    return fib2

for n in range(1, 10): # probando
    print(n, fibonacci(n)) 