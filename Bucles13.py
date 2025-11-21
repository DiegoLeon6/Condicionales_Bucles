num_estudiantes = int(input("Ingrese la cantidad de estudiantes: "))

aprobados = 0
reprobados = 0
suma_notas = 0

for i in range(num_estudiantes):
    codigo = input(f"Ingrese el código del estudiante {i+1}: ")
    nota = float(input("Ingrese la nota definitiva: "))

    suma_notas += nota

    if nota >= 3.0:
        aprobados += 1
    else:
        reprobados += 1

promedio = suma_notas / num_estudiantes

print("\n--- RESULTADOS ---")
print("Aprobados:", aprobados)
print("Reprobados:", reprobados)
print("Promedio del grupo:", promedio)
