Valorarticulo = float(input("Digite el valor de su compra (Recuerda que por compras iguales o mayores a 150000 tienes 5% de descuento): "))


descuento = 0.05


if Valorarticulo >= 150000:
    total = Valorarticulo - (Valorarticulo * descuento)
    print("El total de su compra con descuento es:", total)
else:
    print("El total de su compra es:", Valorarticulo)
