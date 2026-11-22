r =  input()

rl = r.split()

a = float(rl[0])
b = float(rl[1])
c = float(rl[2])

d = (b**2 - 4*a*c)

if d > 0 and a != 0 :
    r1 = (-b + d**0.5)/(2*a)
    r2 = (-b - d**0.5)/(2*a)
    print(f"R1 = {r1:.5f}")
    print(f"R2 = {r2:.5f}")
else:
    print("Impossivel calcular")