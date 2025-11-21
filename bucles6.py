
clave_correcta = "1234"  # Puedes cambiar la clave
intentos = 0
max_intentos = 3

while intentos < max_intentos:
    clave = input("Ingrese la clave: ")
    intentos += 1
    
    if clave == clave_correcta:
        print("Acceso permitido")
        break  # Termina el ciclo si la clave es correcta
    else:
        print("Clave incorrecta")
        
else:
    # Este else se ejecuta si el while terminó sin break
    print("Acceso denegado. Se alcanzó el máximo de intentos.")
