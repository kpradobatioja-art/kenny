#Autor: Joseph Arroyo
#Fecha: 30/06/2025
#Tema: LLene el vector con los cuadrados de los primeros 10 números
numeros = [x**2 for x in range(1, 11)]

print("Los elementos del vector son: ", numeros)

#Sumatoria del vector
print("La sumatoria del vector es: ", sum(numeros))

#Suponiendo que no existe la funcion sum, diseñe su propia función
#que permita sumar todos los elementos del vector 
def sumaVector(vector):
    suma=0
    for x in vector:
        suma=suma+x
    return suma

otroVector = [3,6,10,20]
print("La sumatoria del vector es: ", sumaVector(numeros))
print("La sumatoria del vector es: ", sumaVector(otroVector))