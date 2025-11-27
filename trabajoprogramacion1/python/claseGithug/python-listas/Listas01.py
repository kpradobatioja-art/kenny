#Autor: Joseph Arroyo
#Fecha: 30/06/2025
#Tema: Cree un vestor con los numeros del 1 al 10 
# Calcule La suma de los elementos.
#Imprima solo los numeros pares.

numeros = [1,2,3,4,5,6,7,8,9,10]
print("la suma de los elementos del vector es: ", sum(numeros))

for x in range(1, 10, 2):
    print(numeros[x])
    
#Imprima el valor de la posición 5 
print("El valor de la posición 5 es: ", numeros[5])

#Al valor de la posición 9 multipliquelo por 10
print("El valor de la posición 9 multiplicado por 10 es: ", numeros[9]*10)
 