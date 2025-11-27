
def factorial(num):
    fac=1
    for k in range(1,num+1):
        fac=fac*k
    return fac

print("El factorial de 5 es ", factorial(5))
print("El factorial de 4 es ", factorial(4))

#nuevo for
for nombre in["Ana", "Juan", "Marcos", "Martha", "Maria"]:
    print("Nombre persona: ", nombre)