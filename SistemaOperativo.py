vocal = input("Ingrese un caracter definido entre A, I: ")

print("Su palabra clave es: ", end="")


if vocal == 'a' or vocal == 'A':
    print("Android")
elif vocal == 'i' or vocal == 'I':
    print("IOS")
else:
    print("Invalida")
