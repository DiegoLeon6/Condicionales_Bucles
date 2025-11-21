n = int(input("Ingrese el valor de n: "))

x = 0

while x <= n:
    f = x**3 + x**2 - 5
    print(f"x = {x}  -->  f(x) = {f}")
    x += 2
