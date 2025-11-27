#Autor: Joseph Arroyo
#Fecha: 30/06/2025
#Tema: Diseñe la función que convierta un valor numérico
#equivalente en letras

unidades = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", 
            "siete", "ocho", "nueve", "diez", "once", "doce", "trece",
            "catorce", "quince", "dieciseis", "diecisiete", "dieciocho",
            "diecinueve" ]
decenas = ["cero", "diez", "veinte", "treinta", "cuarenta", "cincuenta",
           "sesenta", "setenta", "ochenta", "noventa"]


centenas = ["", "cien", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos", "setecientos",
            "ochocientos", "novecientos"]



def getUnidades(num):
    if num < 20: #Números de 0 a 19
        resultado = unidades[num]
    return resultado

def getDecenas(num):
    if num < 100:
        #verificar si es una decena cerrada 10-20-30-40...90
        residuo = num % 10
        cociente = int(num / 10) #saca la parte entera de la division
        resultado = decenas[cociente]
        if(residuo!=0):
                resultado = decenas[cociente] + " y " + unidades[residuo]
    return resultado

def getCentenas(num):
    if num < 1000:
        residuo = num % 100
        cociente = int(num / 100)
        resultado = centenas[cociente]
        if(residuo!=0):
            resultado = centenas[cociente] + " y " + getDecenas(residuo)
    return resultado
            

def transformarEnLetras(num):
    if(num <20):
        return getUnidades(num)
    elif (num < 100):
        resultado = getDecenas(num)
    elif (num < 1000):
        resultado = getCentenas(num)
    else:
        resultado = "Fuera de rango"
    return resultado

num = int(input("Ingresa un entero: "))
resultado = transformarEnLetras(num)

print(f"El valor de {num} es {resultado}")

#Desafio: imprimir los numeros del 0 al 99 con su equivalente en letras
for x in range(0,1000):
    print(f"El numero {x} es {transformarEnLetras(x)}")