print("Defina el primer intervalo: ")
min1 = int(input("Minimo 1: "))
max1 = int(input("Maximo 1: "))

print("Defina el segundo intervalo: ")
min2 = int(input("Minimo 2: "))
max2 = int(input("Maximo 2: "))

print("Defina el tercer intervalo: ")
min3 = int(input("Minimo 3: "))
max3 = int(input("Maximo 3: "))


num = int(input("Ahora ingresa un numero entero: "))

if (min1 < num < max1) or (min2 < num < max2) or (min3 < num < max3):
    print(f"El {num} se encuentra dentro de alguno de los intervalos definidos")
else:
    print(f"El {num} no se encuentra dentro de ningún intervalo.")
