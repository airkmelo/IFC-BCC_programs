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
neg = []
z = []
maxze = []
for elemnt in y:
    if elemnt < 0:
        neg.append(elemnt)
    elif elemnt == 0:
        z.append(0)
    elif elemnt > 0:
        maxze.append(elemnt)
        
print(neg)
print(z)
print(maxze)
p = neg + z + maxze
print(p)