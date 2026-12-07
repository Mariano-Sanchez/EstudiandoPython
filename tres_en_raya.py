import random

def dibujo_tablero(casillas):
    print("\033[H\033[J", end="")  # borra la pantalla
    print("+---+---+---+")
    cont = 0
    while cont < 3:
        print("|   |   |   |")
        print("| ", casillas[cont * 3], end="", sep="")
        print(" | ", casillas[cont * 3 + 1], end="", sep="")
        print(" | ", casillas[cont * 3 + 2], " |", sep="")
        print("|   |   |   |")
        print("+---+---+---+")
        cont += 1

def busca_ganador(soluciones, casillas):
    for fila_soluciones in soluciones: # Recorre todas las soluciones "ganadoras"
        cont_X = 0
        cont_O = 0
        cont = 0
        salida = 0
        for celda_soluciones in fila_soluciones: # para cada solución recorre todas las celdas
            if celda_soluciones == 1:
                if casillas[cont] == "X":
                    cont_X += 1
                elif casillas[cont] == "O":
                    cont_O += 1
            cont += 1
            if cont_X == 3:
                salida = 1
                break
            elif cont_O == 3:
                salida = 2
                break
    return salida

soluciones = (
    (1, 1, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 1, 1, 1, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 1, 1, 1),
    (1, 0, 0, 1, 0, 0, 1, 0, 0),
    (0, 1, 0, 0, 1, 0, 0, 1, 0),
    (0, 0, 1, 0, 0, 1, 0, 0, 1),
    (1, 0, 0, 0, 1, 0, 0, 0, 1),
    (0, 0, 1, 0, 1, 0, 1, 0, 0),
)

# Comentrio 2
# Definición del contenido
casillas = [1, 2, 3, 4, 5, 6, 7, 8, 9]
jugadas = 0  # inicializa el contador de las jugadas

# dibuja el tablero vacío
dibujo_tablero(casillas)

jugando = True
while jugando:
    #
    # Juega la máquina ---------------------------------------------------------------------------
    #
    if jugadas == 0:
        # la m-aquina hace su primera jugada, coloca fica en la casilla central
        pos_máquina = 5
    else:
        # ma máquina da números aleatorios hasta que encuentra una casilla libre
        ver = True
        while ver:
            pos_máquina = random.randint(1, 9)
            # verifico que la casilla está libre
            if casillas[pos_máquina - 1] == pos_máquina:
                ver = False

    # Inroduzco la jugada de la máquina en su casilla
    casillas[pos_máquina - 1] = "X"

    dibujo_tablero(casillas)
    #
    # Juega el usuario ---------------------------------------------------------------------------
    #
    ver = True
    duplicado = True
    while duplicado:
        pos_máquina = int(input("Elija la casilla para su jugada: "))
        # verifico que la casilla está libre
        if  (pos_máquina>= 1 and pos_máquina <=9) and casillas[pos_máquina - 1] == pos_máquina:
            duplicado = False
        else:
            print("Valor no correcto, fuera de rango o casilla ya ocupada")

    # Inroduzco la jugada del usuario en su casilla
    casillas[pos_máquina - 1] = "O"

    dibujo_tablero(casillas)

    ganador = busca_ganador(soluciones, casillas)
    if ganador == 0: # todavía no hay un ganador
        # Verifica si quedan casillas libres
        casillas_libres = True
        for c in range(1, 10):
            if casillas[c-1] == c:
                casillas_libres = False # no quedan celdas libres
                break
        if casillas_libres == False:
            print("Se terminó la partida sin ganador, no quedan celdas libres")
            jugando == False
    elif ganador == 1:
        print("Enhorabuena, ha ganado el ordenador")
        jugando == False
    elif ganador ==2:
        print("Enhorabuena, ha gando el jugador")
        jugando == False

dibujo_tablero(casillas)