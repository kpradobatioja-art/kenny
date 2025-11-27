#Autor: Joseph Arroyo
#Fecha: 09/06/2025
#Tema: - adivina el numero correcto

from random import * #libreria para numeros aliatorios 

numero = randint(1,30)


#pedir al usuario que adivine el numero
print("Adivina el número entre 1 y 30. Gana un iphone ")
print("===============================================")
oportunidades = 4
count = 0
ganaste = False
while count < oportunidades and ganaste==False:
    count = count + 1
    print()
    print("Intento # ", count)
    numUsuario = int(input("Ingresa tu número: "))

    #preguntar si son iguales, y si no son iguales dar, pistas al usuario
    if numUsuario > numero:
        print("El numero que inmgresaste esta muy alto ingresa uno más bajo")
    elif numUsuario < numero:
        print("El numero que ingresaste esta muy bajo")
    else:
        ganaste = True
        
if ganaste:    
    print("Felicidades. Ganaste!!!")
else:
    print("El número premiado es ", numero)
    print("Sigue intentandolo")
    
