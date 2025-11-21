print("Defina los datos dados")
a = float(input("Defina a: "))
b = float(input("Defina b: "))
c = float(input("Defina c: "))


discriminante = b**2 - 4*a*c

if a != 0:
    if discriminante >= 0:
        print("Tiene Solución")
    else:
        print("No Tiene Solución")
else:
    print("El valor de (a) no puede ser 0, por tanto no tiene solución")
