#ATSM-Alg-042-Ex-09
x = float(input())
r = x/2
while abs((r * r) - x ) > 10**(-12):
    r = (r + (x/r))/2

print(r)