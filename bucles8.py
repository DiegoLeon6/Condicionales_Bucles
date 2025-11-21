# Pedir número al usuario
n = int(input("Ingrese un número entero mayor que 0: "))

suma = 0.0

for i in range(1, n + 1):
    suma += 1 / i  # Sumar cada término de la serie armónica

print("Suma de la serie armónica hasta 1/{}: {:.6f}".format(n, suma))
