#Autor: Joseph Arroyo
#Fecha: 24/06/2025
#Tema: Diseñe una funcion que salude al usuario

# Función 1: Saludar a una persona
def saludar(nombre):
  """
  Esta función toma un nombre como argumento y devuelve un saludo.
  """
  return f"¡Hola, {nombre}!"

# Llamada a la función saludar
nombre_usuario = "Ana"
mensaje = saludar(nombre_usuario)
print(mensaje) # Salida: ¡Hola, Ana!