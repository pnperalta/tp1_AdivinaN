'''Proyecto 1: Adivina el Número (Lógica Forense)'''
import random 
num = random.choice(range(0,100))
intentos = 0 
acertado = False

print ("Elige un número del 0 al 100")

while True: 
    usuario = int(input("Introduce el número acá: "))
    intentos +=1 
    if usuario < num:
        print ("Más alto")
    elif usuario > num:
        print ("Más bajo")
    else:
        print ("¡Felicidades! Acertaste en " + str(intentos) + " intentos")
        print ("Fin del juego")