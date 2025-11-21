tabla = int(input("¿Qué tabla deseas repasar (1 a 20)?: "))

if tabla < 1 or tabla > 20:
    print("Tabla fuera de rango.")
else:
    aciertos = 0

    for i in range(1, 11):
        respuesta = int(input(f"{tabla} x {i} = "))
        if respuesta == tabla * i:
            print("¡Correcto!")
            aciertos += 1
        else:
            print("Incorrecto. La respuesta era:", tabla * i)

    print("\nAciertos totales:", aciertos)

    if aciertos <= 5:
        print("Valoración: Insuficiente")
    elif aciertos <= 7:
        print("Valoración: Aceptable")
    elif aciertos <= 9:
        print("Valoración: Sobresaliente")
    else:
        print("Valoración: Excelente")
