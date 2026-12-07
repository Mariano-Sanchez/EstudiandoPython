while True:
    try:
        semilla = int(input("Ingrese un número entero como semilla: "))
        break # Si la conversión a int funciona, salimos de este bucle
    except ValueError:
        print("¡Ups! Eso no es un número entero válido. Inténtalo de nuevo.")
        
contador = 0
iter_max = 1000
maximo = semilla  # Empezamos asumiendo que el valor inicial es el máximo

if semilla > 1:
    while semilla != 1 and contador < iter_max:
        contador += 1
        if semilla % 2 == 0:
            semilla = semilla // 2
        else:
            semilla = 3 * semilla + 1
        
        # Si la nueva semilla es mayor que nuestro máximo guardado, la actualizamos
        if semilla > maximo:
            maximo = semilla
            
        print(f"Iteración {contador}: semilla = {semilla}")
        
    if semilla == 1:
        print(f"Se ha alcanzado el valor 1. El pico más alto alcanzado fue: {maximo}")
    else:
        print(f"Se ha alcanzado el límite de iteraciones ({iter_max}).")
else:
    print("La semilla debe de ser un número entero mayor que 1.")