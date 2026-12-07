# 1. DEFINICIÓN DE LA FUNCIÓN (La receta)
def ordenar_burbuja(lista_desordenada):
    # Hacemos una copia para no alterar la lista original
    lista = lista_desordenada.copy()
    
    cambio = True
    while cambio:
        cambio = False
        # Comparamos cada elemento con el siguiente
        for i in range(len(lista) - 1):
            if lista[i] > lista[i + 1]:
                # Intercambio de posiciones
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
                cambio = True
                
    return lista

# 2. PROGRAMA PRINCIPAL (Donde se ejecuta todo)
if __name__ == "__main__":
    # Creamos nuestra lista desordenada
    numeros_al_azar = [8, 10, 6, 2, 4]
    
    print("1. Lista original:", numeros_al_azar)
    
    # LLAMADA A LA FUNCIÓN: Le enviamos la lista desordenada y guardamos el resultado
    resultado = ordenar_burbuja(numeros_al_azar)
    
    print("2. Lista devuelta por la función:", resultado)
    print("3. Comprobación (la original sigue intacta):", numeros_al_azar)