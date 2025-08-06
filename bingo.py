import random

def menu():
    print("Bienvenido al juego del Bingo de Stiven")
    print("Debes ingresar 10 números diferentes entre 1 y 100.")
    print("Si repites un número, debes ingresar otro.")
    print("Puedes escribir 's' para salir antes de terminar.\n")

    tarjeton = []  # Números del jugador
    contador = 0   # Contador manual

    while contador < 10:
        entrada = input(f"Ingrese el número {contador+1}: ")

        if entrada.lower() == "s":
            print("Has salido del juego.")
            return

        if not entrada.isdigit():
            print("Debes ingresar solo números.")
            continue

        numero = int(entrada)

        if numero < 1 or numero > 100:
            print("El número debe estar entre 1 y 100.")
            continue

        if numero in tarjeton:
            print("Ya ingresaste ese número.")
            continue

        tarjeton.append(numero)
        contador += 1

    print("\nTus números del tarjetón son:", tarjeton)

    ganadores = random.sample(range(1, 101), 10)
    print("Números ganadores:", ganadores)

    aciertos = 0
    for numero in tarjeton:
        if numero in ganadores:
            aciertos += 1

    print(f"\nAciertos: {aciertos} de 10")

    if aciertos == 10:
        print("¡Felicidades! ¡Ganaste el B_Bingo con todos los aciertos!")
    else:
        print("Gracias por jugar. Sigue intentando.")

menu()
