#please_please_please-Sabrina_Carpinteira

x = input()
y = []
while x != "":
    
    if x in y:
        None
    else:
        y.append(x)

    x = input()

y = [int(i) for i in y]
negativos_caralho = []
zerowzes = []
alegria = []
for elemento_cuceta in y:
    if elemento_cuceta < 0:
        negativos_caralho.append(elemento_cuceta)
    elif elemento_cuceta == 0:
        zerowzes.append(0)
    elif elemento_cuceta > 0:
        alegria.append(elemento_cuceta)
        
print(negativos_caralho)
print(zerowzes)
print(alegria)
p = negativos_caralho + zerowzes + alegria
print(p)