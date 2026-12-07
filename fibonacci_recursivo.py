def fibonacci(n):
    if n < 1:
        return None  # Fibonacci is not defined for zero or negative numbers
    if n < 3:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

for n in range(1, 10): # probando
    print(n, fibonacci(n)) 