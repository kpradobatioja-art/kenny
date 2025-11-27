#Autor: Joseph Arroyo
#Fecha: 09/06/2025
#Ejercicio 1: Tabla de multiplicar de 10
#Ejercicio 2: Pida al usuario la tabla que desea imprimir

print("Tablas de multiplicar")
tablaMul = int(input("Ingresa tu número: ")) 
for i in range(1,13):
    print (tablaMul, " x ", i, "=", tablaMul*i)

