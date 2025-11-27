#Autor: Joseph Arroyo
#Fecha: 30/06/2025
#Tema: Encuentre el valor minimo de y maximo de un vector
vector = [10, 11, 4, 12, 200, 34, 67, 344, 45, 77, 89]

print("El valor minimo del vector es: ", min(vector))
print("El valor minimo del vector es: ", max(vector))

#Suponiendo que no existe la funcion max, dieseñe la función que encuentre el valor 
#minimo del vector
def ValorMin(vector):
    minimo = vector[0]
    for x in vector:
        if x < minimo:
            minimo = x
    return minimo
    

print("El valor minimo es: ", ValorMin(vector))

#Suponiendo que no existe max, diseñe la función
#que encuentre el mayor maximo del vector
def ValorMax(vector):
    maximo = vector[0]
    for x in vector:
        if x > maximo:
            maximo = x
    return maximo

print("El valor minimo es: ", ValorMax(vector))
            