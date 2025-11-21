# Pedir número al usuario
n = int(input("Ingrese un número entero: "))

while n >= 0:
    if n % 7 == 0 and n != 0:
        print(n, "- ¡Alerta! múltiplo de 7")
    else:
        print(n)
    n -= 1  # Decrementar en 1
