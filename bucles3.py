suma = 0  # Acumulador de números positivos

while True:
    n = int(input("Ingrese un número (0 para terminar): "))
    
    if n == 0:
        break  # Terminar el ciclo si el usuario ingresa 0
    
    if n < 0:
        continue  # Ignorar números negativos
    
    suma += n  # Sumar números positivos

print("Suma total de los números positivos:", suma)
