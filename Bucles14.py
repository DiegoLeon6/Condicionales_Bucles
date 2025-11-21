numero = int(input("Ingrese un número entero positivo: "))

if numero > 0:
    # Convertimos a cadena para contar las cifras
    numero_str = str(numero)
    
    cantidad_cifras = len(numero_str)
    
    suma_cifras = 0
    for cifra in numero_str:
        suma_cifras += int(cifra)

    print("Cantidad de cifras:", cantidad_cifras)
    print("Sumatoria de cifras:", suma_cifras)

else:
    print("El número no es positivo.")
