volumen = float(input("Indique el volumen (Litros) que se evidencia en el tanque: "))


if volumen < 250:
    print("Abra la llave para que el tanque suba su nivel al indicado")
elif volumen > 450:
    print("Cierre la llave, no sobrepase el nivel indicado")
else:
    print("El nivel está en el parámetro indicado, no abra la llave")
