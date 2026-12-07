# %%
def is_year_leap(year):
    """
    Determina si un año es bisiesto.
    Regla del calendario gregoriano:
    - Divisible por 4 Y NO divisible por 100
    - O divisible por 400
    En Python, '%' es el operador módulo (resto de la división)
    y no requiere declarar tipos de variables como en Fortran.
    """
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# Datos de prueba
test_data = [1900, 2000, 2016, 1987]
test_results = [False, True, True, False]

# Iteración idiomática en Python: 'zip' combina dos listas elemento a elemento.
# Evita usar índices numéricos (como en Fortran o VBA).
for year, expected in zip(test_data, test_results):
    # Formato de cadenas F-string (similar a un PRINT estructurado)
    # 'end=""' evita el salto de línea automático de print()
    print(f"{year} -> ", end="")
    
    result = is_year_leap(year)
    
    if result == expected:
        print("OK")
    else:
        print("Fallido")