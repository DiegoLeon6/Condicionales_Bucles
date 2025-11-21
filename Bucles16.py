n = int(input("Ingrese la cantidad de estudiantes: "))

android = 0
ios = 0

for i in range(n):
    codigo = input(f"Ingrese el código del estudiante {i+1}: ")
    voto = input("Plataforma (Android/iOS): ").lower()

    if voto == "android":
        android += 1
    elif voto == "ios":
        ios += 1
    else:
        print("Opción inválida. No se contará en los resultados.")

print("\n--- RESULTADOS ---")
print("Votos Android:", android)
print("Votos iOS:", ios)

if android > ios:
    print("Plataforma elegida: ANDROID")
elif ios > android:
    print("Plataforma elegida: iOS")
else:
    print("Empate. Se requiere otro mecanismo de elección.")
