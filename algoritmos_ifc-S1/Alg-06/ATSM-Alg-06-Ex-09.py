
v = input()
t = 0
x =0
tl = []
while v != "":

    v=int(v)
    t += v
    tl.append(v)
    v = input()
    x += 1

m = t/x
tlmin=[]
tlmed=[]
tlmax=[]
for i in tl:
    if i == m:
        tlmed.append(i)
    elif i > m:
        tlmax.append(i)
    else:
        tlmin.append(i)
print("Lista dos abaixo da média:")
print(tlmin)
print("Lista de médios:")
print(tlmed)
print("Lista dos acima da média:")
print(tlmax)

