# Pedir números al usuario
N = int(input("Ingrese el primer número (N): "))
M = int(input("Ingrese el segundo número (M): "))

encontrado = False  # Para saber si hallamos algún múltiplo

# Recorremos el rango de N a M inclusive
for i in range(N, M + 1):
    if i % 9 == 0:
        print("Primer múltiplo de 9:", i)
        encontrado = True
        break  # Salimos del ciclo al encontrar el primero

if not encontrado:
    print("No hay múltiplos de 9 en el rango")
