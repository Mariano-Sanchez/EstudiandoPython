bloques = int(input("Ingrese el número de bloques: "))
filas = 0
bloques_restantes = bloques
if bloques > 0:
    while bloques_restantes > filas:
        filas += 1
        print(filas * "*")
        bloques_restantes -= filas

print(f"Con {bloques} bloques la altura de la pirámide que se pueden construir es de {filas} filas y sobran {bloques_restantes} bloques.")