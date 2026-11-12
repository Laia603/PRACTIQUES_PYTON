
import random
import time

ranking = []

# ==========================
# FUNCIONES
# ==========================

def calcular_puntos(intentos, segundos):
    puntos = 200 - (intentos * 10) - int(segundos)

    if puntos < 10:
        puntos = 10

    return puntos


def mostrar_ranking():
    print("\n===== RANKING =====")

    if len(ranking) == 0:
        print("Todavía no hay puntuaciones.")
    else:
        ranking.sort(reverse=True)

        posicion = 1

        for puntuacion in ranking:
            print(posicion, "-", puntuacion, "puntos")
            posicion += 1

            if posicion > 5:
                break

    print()


def elegir_dificultad():

    print("\nDIFICULTAD")
    print("1. Fácil (1-50)")
    print("2. Media (1-100)")
    print("3. Difícil (1-500)")

    opcion = input("Elige dificultad: ")

    if opcion == "1":
        return 50

    elif opcion == "2":
        return 100

    else:
        return 500


def modo_un_jugador():

    maximo = elegir_dificultad()

    numero_secreto = random.randint(1, maximo)

    intentos = 0

    print("\nLa máquina ha pensado un número entre 1 y", maximo)

    inicio = time.time()

    while True:

        intento = int(input("Introduce tu número: "))

        intentos += 1

        if intento < numero_secreto:
            print("Te has quedado corto.")

        elif intento > numero_secreto:
            print("Te has pasado.")

        else:

            fin = time.time()

            segundos = int(fin - inicio)

            puntos = calcular_puntos(intentos, segundos)

            print("\n¡¡CORRECTO!!")
            print("Intentos:", intentos)
            print("Tiempo:", segundos, "segundos")
            print("Puntuación:", puntos)

            ranking.append(puntos)

            break


def modo_dos_jugadores():

    maximo = elegir_dificultad()

    print("\nJugador 1")

    numero_secreto = int(
        input("Introduce un número entre 1 y " + str(maximo) + ": ")
    )

    print("\n" * 40)

    print("Jugador 2, intenta adivinarlo")

    intentos = 0

    inicio = time.time()

    while True:

        intento = int(input("Tu intento: "))

        intentos += 1

        if intento < numero_secreto:
            print("Te has quedado corto.")

        elif intento > numero_secreto:
            print("Te has pasado.")

        else:

            fin = time.time()

            segundos = int(fin - inicio)

            puntos = calcular_puntos(intentos, segundos)

            print("\n¡¡ACERTASTE!!")
            print("Intentos:", intentos)
            print("Tiempo:", segundos, "segundos")
            print("Puntuación:", puntos)

            ranking.append(puntos)

            break


def modo_contrarreloj():

    maximo = elegir_dificultad()

    numero_secreto = random.randint(1, maximo)

    print("\nTienes 30 segundos para adivinarlo.")

    inicio = time.time()

    intentos = 0

    while True:

        tiempo_actual = int(time.time() - inicio)

        if tiempo_actual >= 30:
            print("\nTiempo agotado.")
            print("El número era:", numero_secreto)
            break

        print("Tiempo restante:", 30 - tiempo_actual)

        intento = int(input("Número: "))

        intentos += 1

        if intento < numero_secreto:
            print("Te has quedado corto.")

        elif intento > numero_secreto:
            print("Te has pasado.")

        else:

            puntos = calcular_puntos(intentos, tiempo_actual) + 50

            print("\n¡¡GANASTE!!")
            print("Tiempo empleado:", tiempo_actual)
            print("Intentos:", intentos)
            print("Puntuación:", puntos)

            ranking.append(puntos)

            break


def modo_inverso():

    maximo = elegir_dificultad()

    print("\nPiensa un número entre 1 y", maximo)
    print("No hagas trampas 😄")

    minimo = 1

    intentos = 0

    while True:

        intento_maquina = (minimo + maximo) // 2

        intentos += 1

        print("\nMi número es:", intento_maquina)

        print("M = tu número es Mayor")
        print("m = tu número es Menor")
        print("C = Correcto")

        respuesta = input("Respuesta: ")

        if respuesta == "C":

            print("\n¡He adivinado tu número!")
            print("Intentos utilizados:", intentos)

            break

        elif respuesta == "M":

            minimo = intento_maquina + 1

        elif respuesta == "m":

            maximo = intento_maquina - 1


# ==========================
# MENU PRINCIPAL
# ==========================

while True:

    print("\n======================")
    print(" ADIVINA EL NÚMERO ")
    print("======================")
    print("1. Un jugador")
    print("2. Dos jugadores")
    print("3. Contrarreloj")
    print("4. Modo inverso")
    print("5. Ver ranking")
    print("6. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        modo_un_jugador()

    elif opcion == "2":
        modo_dos_jugadores()

    elif opcion == "3":
        modo_contrarreloj()

    elif opcion == "4":
        modo_inverso()

    elif opcion == "5":
        mostrar_ranking()

    elif opcion == "6":
        print("Hasta la próxima.")
        break

    else:
        print("Opción incorrecta.")