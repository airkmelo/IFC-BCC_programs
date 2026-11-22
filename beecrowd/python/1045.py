#naofinalizado

nm = input()

nm = nm.split()

a = float(nm[0])
b = float(nm[1])
c = float(nm[2])

x = max(a,b,c)
z = min(a,b,c)
y = a+b+c - (x+z)

if x >= y+z:
    print("NAO FORMA TRIANGULO")
elif x**2 == (z**2+y**2):
    print("TRIANGULO RETANGULO")
    if x == y == z:
        print("TRIANGULO EQUILATERO")
    elif x == y or x == z or y == z:
        print("TRIANGULO ISOSCELES")
elif x**2 > z**2 + y **2:
    print("TRIANGULO OBTUSANGULO")
    if x == y == z:
        print("TRIANGULO EQUILATERO")
    elif x == y or x == z or y == z:
        print("TRIANGULO ISOSCELES")
elif x**2 < y**2 + z**2:
    print("TRIANGULO ACUTANGULO")
    if x == y == z:
        print("TRIANGULO EQUILATERO")
    elif x == y or x == z or y == z:
        print("TRIANGULO ISOSCELES")