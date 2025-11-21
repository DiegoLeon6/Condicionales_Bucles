tipo = input("Indique el tipo de articulo elegido (Textil, Electrodomestico, Elementos de cocina, Video juego): ")


tipoText = "Textil"
tipoElec = "Electrodomestico"
tipoCoci = "Elementos de cocina"
tipoVidej = "Video juego"

if tipo == tipoText:
    print("Tienes descuento del 0%")
elif tipo == tipoElec:
    print("Tienes descuento del 3.7%")
elif tipo == tipoCoci:
    print("Tienes descuento del 4.2%")
elif tipo == tipoVidej:
    print("Tienes descuento del 7.8%")
else:
    print("Articulo no valido")
