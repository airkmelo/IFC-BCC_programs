
c = input()

lc= c.split()

a = int(lc[0])
b = int(lc[1])

o1 = 4.00
o2 = 4.50
o3 = 5.00
o4 = 2.00
o5 = 1.50

if a == 1 :
    a = o1
elif a == 2:
    a = o2
elif a == 3:
    a = o3
elif a == 4:
    a = o4
elif a == 5:
    a = o5

t = a*b
print(f"Total: R$ {t:.2f}")
