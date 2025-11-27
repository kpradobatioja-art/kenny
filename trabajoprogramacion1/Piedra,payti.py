import random
#Diseñe la funcion que devuelva o Piedra o Papel o Tijera

def getOpcionCPU():
    opciones = ["Piedra", "Papel", "Tijera"]
    return random.choice(opciones)

#Funcion que define quien gana el juego
def Ganador(opcionUsuario, opcionCPU):
    opcionUsuario = opcionUsuario.lower()
    opcionCPU = opcionCPU.lower()
    if opcionUsuario.lower() == opcionCPU:
        print("Se trata de un Empate")
    elif (opcionUsuario=="piedra" and opcionCPU=="Tijera")\
        or (opcionUsuario=="papel" and opcionCPU=="piedra")\
        or (opcionUsuario=="tijera" and opcionCPU=="papel"):
            print("Eres el ganador!!!")
    else:
        print("Gano la computadora!!!")

#Preguntar al usuario si desea seguir jugando
continuar ="si"
while continuar=="si":
    opcionCPU = getOpcionCPU().lower()
    opcionUsuario= input("Escribe Piedra, Papel o Tijera: ")
    print("La opcion del CPU es: ", opcionCPU)
    print("Tu opcion es: ", opcionUsuario)
    Ganador(opcionUsuario, opcionCPU)
    print()
    continuar = input("Desea seguir jugando si/no: ")


