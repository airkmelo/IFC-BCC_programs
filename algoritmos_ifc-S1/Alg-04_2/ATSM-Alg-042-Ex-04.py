#ATSM-042-Ex-04.py

x = int(input("Digite a coordenada x do 1º ponto: "))
y = int(input("Digite a coordenada y do 1º ponto: "))
z = 2
d = 0

xp = x
yp = y
x1 = x
while x1 != "" :
    x1 = input(f"Digite a coordenada x do {z}º ponto (enter para sair): ")
    if z == 2 and x1 == "": 
        d = 0.0
        break
    if x1 !="":
        x1 = float(x1)
        y1 = float(input(f"Digite a coordenada y do {z}º ponto: "))
        d = d + ((y1-y)**2+(x1-x)**2)**0.5
    if x1 == "" :
        x = float(x)
        y = float(y)
        d = d + ((xp - x)**2+(yp - y)**2)**0.5
    x = x1
    y = y1
    x1 = str(x1)
    z += 1

print(f"O perímetro deste polígono é igual a {d}")