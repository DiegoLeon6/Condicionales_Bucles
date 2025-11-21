numero = int(input("Ingrese un número entero positivo: "))

if numero > 0:
    numero_str = str(numero)
    n = len(numero_str)
    
    suma = 0
    for cifra in numero_str:
        suma += int(cifra) ** n

    if suma == numero:
        print(numero, "ES un número de Armstrong")
    else:
        print(numero, "NO es un número de Armstrong")
else:
    print("El número no es positivo.")
