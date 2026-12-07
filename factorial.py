def factorial_function(n):
    if n < 0:
        return None  # Factorial is not defined for negative numbers
    elif n < 2:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

for n in range(0, 6): # probando
    print(n, factorial_function(n)) 