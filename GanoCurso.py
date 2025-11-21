Nota1 = float(input("Digite la nota 1 (0.0 - 5.0): "))
Nota2 = float(input("Digite la nota 2 (0.0 - 5.0): "))
Nota3 = float(input("Digite la nota 3 (0.0 - 5.0): "))
Nota4 = float(input("Digite la nota 4 (0.0 - 5.0): "))
Nota5 = float(input("Digite la nota 5 (0.0 - 5.0): "))


definitiva = (Nota1 + Nota2 + Nota3 + Nota4 + Nota5) / 5

if 3.5 <= definitiva < 5.0:
    print("Aprobaste el curso:", definitiva)
else:
    print("Desaprobaste:", definitiva)
