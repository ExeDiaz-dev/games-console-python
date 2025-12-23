from random import *

nombre = input("\nIngrese su nombre:")

while True:
    numero_sorteado= randint(1,100)
    intentos = 8
    print("\nComenzando el juego...")
    while intentos>0:
        try:
            numero_ingresado=int(input("\nIngrese un numero entre el 1 y el 100\n"))
        except ValueError:
            print("\nDebes ingresar un numero válido\n")
            continue
        
        if not (1<=numero_ingresado<=100):
            print("\nEl numero no está dentro del rango\n")
            continue
        
        if numero_ingresado == numero_sorteado:
            print("\n\nFelicitaciones! Acertaste el número sorteado")
            break
        elif numero_ingresado > numero_sorteado:
            print("\nEl numero ingresado es mayor\n")
        else:
            print("\nEl numero ingresado es menor\n")
            
        intentos -= 1
        print(f"\nTe quedan {intentos} intentos\n")
    if intentos == 0:
        print(f"\nSe acabaron los intentos. El numero era {numero_sorteado}")

    jugar = input("Quieres jugar de nuevo? (s/n)").lower()
    if jugar != 's':
        print("Gracias por jugar\n")
        break
