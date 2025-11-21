n = int(input("Ingrese un número entero para calcular su factorial: "))

if n < 0:
    print("Los números negativos NO tienen factorial.")
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i

    print("El factorial de", n, "es:", factorial)
