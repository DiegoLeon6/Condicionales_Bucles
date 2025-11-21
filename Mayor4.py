num1 = float(input("Numero 1: "))
num2 = float(input("Numero 2: "))
num3 = float(input("Numero 3: "))
num4 = float(input("Numero 4: "))

if num1 > num2 and num1 > num3 and num1 > num4:
    print(f"{num1} es el mayor de todos los numeros")
elif num2 > num1 and num2 > num3 and num2 > num4:
    print(f"{num2} es el mayor de todos los numeros")
elif num3 > num1 and num3 > num2 and num3 > num4:
    print(f"{num3} es el mayor de todos los numeros")
elif num4 > num1 and num4 > num2 and num4 > num3:
    print(f"{num4} es el mayor de todos los numeros")
else:
    print("Hay dos o más números iguales y mayores")
