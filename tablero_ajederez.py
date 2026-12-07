# 1. Definición de la función
def dibujar_tablero(tablero_actual):
# 2. Generar e imprimir encabezados automáticamente
    columnas = ["A", "B", "C", "D", "E", "F", "G", "H"]
    # Imprime el encabezado
    print("     " + "   ".join(columnas))  # Une los elementos separados por espacios

# 3. Dibujar el tablero dinámicamente leyendo el diccionario
    for fila in range(8, 0, -1):
            casillas = [tablero_actual.get((col, fila), ".") for col in columnas]
            print(f"{fila} |  " + "   ".join(casillas))
#-------------------------------------------------------------------------------------
#
# Programa principal

# 1. Definición de variables

# Coordenadas de las piezas mediante un diccionario
# La clave es una tupla (columna, fila)
# Torre blanca: ♖, Rey blanco: ♔, Dama blanca: ♕, Peón blanco: ♙
# Caballo blanco: ♘, Alfil blanco: ♗, Reina blanca: ♙
# Peón negro: ♟, Torre negra: ♜, Rey negro: ♚, Dama negra: ♛
# Caballo negro: ♞, Alfil negro: ♝, Reina negra: ♙
tablero = {
    ("A", 1): "♖", ("H", 1): "♖",  # Torres blancas
    ("A", 8): "♜", ("H", 8): "♜",  # Torres negras
    ("C", 4): "♔",  # Rey blanco
    ("E", 5): "♟",  # Peón negro
}

# 2. Llamada a la función
dibujar_tablero(tablero)