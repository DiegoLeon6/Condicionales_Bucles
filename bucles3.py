
while True:
    n = int(input("Ingrese un número (0 para terminar): "))
    
    if n == 0:
        break 
    
    if n < 0:
        continue  
    
    suma += n  

print("Suma total de los números positivos:", suma)

