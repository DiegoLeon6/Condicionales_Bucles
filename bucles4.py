while True:
    # Mostrar menú
    print("\nMENU:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Salir")
    
    opcion = input("Seleccione una opción (1-3): ")
    
    if opcion == "1":
        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))
        print("Resultado:", a + b)
    
    elif opcion == "2":
        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))
        print("Resultado:", a - b)
    
    elif opcion == "3":
        print("Programa finalizado.")
        break  # Salir del ciclo
    
    else:
        print("Opción no válida. Intente de nuevo.")
