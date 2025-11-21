
N = int(input("Ingrese un número N: "))

a, b = 0, 1


fibonacci = []

while a <= N:
    fibonacci.append(a)
    a, b = b, a + b  


print("Serie Fibonacci hasta", N, ":", fibonacci)

