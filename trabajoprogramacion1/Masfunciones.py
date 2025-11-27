#1. Diseñe la funcion que imprime una tabla de multiplicar que se pasa como parametro
def ImprimeTabla(tabla):
    
    for k in range(1,13):
        print(f"{tabla} x {k} = {tabla*k}")
    print()
    
ImprimeTabla(5)
ImprimeTabla(8)
ImprimeTabla(10)
    
#imprima las 20 primeras tablas de multiplicar

  
#2. Diseñe la funcion que calcule el factorial de un numero
def Factorial(num):
    if num==0 or num==1:
        return 1
    else:
        fac=1
        for x in range(1,num+1):
            fac = fac * x
    return

        
Factorial(6)


#Diseñe la funcion que genere la serie de Fibonacci. La funcion recive un parametro que
#indica el total de elementos en la serie

def generar_fibonacci(n):
 
  for i in range(2, n):
    siguiente_numero = fibonacci_serie[i-1] + fibonacci_serie[i-2]
    fibonacci_serie.append(siguiente_numero)
    
  return fibonacci_serie

# --- Ejemplos de uso ---

print("Serie de Fibonacci con 0 elementos:", generar_fibonacci(0))
print("Serie de Fibonacci con 1 elemento:", generar_fibonacci(1))
print("Serie de Fibonacci con 2 elementos:", generar_fibonacci(2))
print("Serie de Fibonacci con 5 elementos:", generar_fibonacci(5))
print("Serie de Fibonacci con 10 elementos:", generar_fibonacci(10))
print("Serie de Fibonacci con 15 elementos:", generar_fibonacci(15))
print("Serie de Fibonacci con un parámetro no válido (cadena):", generar_fibonacci("abc"))
print("Serie de Fibonacci con un parámetro no válido (negativo):", generar_fibonacci(-5))
print("Serie de Fibonacci con un parámetro no válido (flotante):", generar_fibonacci(7.5))