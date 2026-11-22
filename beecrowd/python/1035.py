i = input()

l = i.split()

a = int(l[0])
b = int(l[1])
c = int(l[2])
d = int(l[3])
s1= c+d
s2= a+b
if b > c and d > a and (a % 2) == 0 and c > 0 and d > 0 and s1 > s2 :
    print("Valores aceitos")
else :
    print("Valores nao aceitos")