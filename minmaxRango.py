print("Defina un Max y Min.")
minimo = int(input("Indique un Minimo: "))
maximo = int(input("Indique un Maximo: "))


num = int(input("Ahora digita un numero entero: "))


if minimo <= num <= maximo:
    print(f"Se encuentra dentro del intervalo definido Minimo: {minimo} Maximo: {maximo}")
else:
    print(f"Se encuentra fuera del intervalo definido Minimo: {minimo} Maximo: {maximo}")
