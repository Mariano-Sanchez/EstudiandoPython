def is_prime(num):
    """
    Determina si un número es primo.
    Un número es primo si es mayor que 1 y solo es divisible por 1 y por sí mismo.
    """
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True

# Datos de prueba
test_data = range(1, 20)
print("Números primos encontrados:")
print([num for num in test_data if is_prime(num)])