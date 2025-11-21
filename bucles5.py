# Pedir número al usuario
n = int(input("Ingrese un número entero: "))

numero = abs(n)  # Para manejar negativos
invertido = 0

while numero > 0:
    digito = numero % 10        # Extraer último dígito
    invertido = invertido * 10 + digito  # Construir número invertido
    numero = numero // 10        # Eliminar último dígito

# Mantener signo si el número original era negativo
if n < 0:
    invertido = -invertido

print("Número invertido:", invertido)
