#ATSM-Alg-042-Ex-10

karolconkas=input()
t = ""
karolconkas = karolconkas.lower()
for i in karolconkas:
    t = i + t

if t == karolconkas:
    print(t)
    print("palíndromo")
else:
    print(t)
    print("nao é palíndromo")