#Autor: Joseph Arroyo
#Fecha: 24/06/2025
#Tema: Diseñe una funcion que verifique si un numero es par.

# Función 2: Verificar si un número es par
def es_par(numero):
  """
  Esta función toma un número entero como argumento y devuelve True si es par, False si es impar.
  """
  return numero % 2 == 0

# Llamadas a la función es_par
print(f"¿Es 4 par? {es_par(4)}") # Salida: ¿Es 4 par? True
print(f"¿Es 7 par? {es_par(7)}") # Salida: ¿Es 7 par? False