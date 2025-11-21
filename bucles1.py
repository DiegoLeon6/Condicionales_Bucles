# Pedir al usuario el límite
N = int(input("Ingrese un número N: "))

# Primeros dos términos
a, b = 0, 1

# Lista para almacenar la serie
fibonacci = []

while a <= N:
    fibonacci.append(a)
    a, b = b, a + b  # Actualizar los dos términos

# Mostrar la serie
print("Serie Fibonacci hasta", N, ":", fibonacci)
