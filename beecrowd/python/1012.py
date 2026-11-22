i = input()

s = i.split()

a = float(s[0])
b = float(s[1])
c = float(s[2])

t = a*c/2
cl = (c**2)*3.14159
z = ((a+b)*c)/2
q = b**2
r = a*b

print(f"TRIANGULO: {t:.3f}")
print(f"CIRCULO: {cl:.3f}")
print(f"TRAPEZIO: {z:.3f}")
print(f"QUADRADO: {q:.3f}")
print(f"RETANGULO: {r:.3f}")