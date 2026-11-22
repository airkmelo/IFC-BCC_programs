#ATSM-Alg-042-Ex-11

karolconkas= input()
t = ""
karolconkas = karolconkas.lower()
for i in karolconkas:
    t = i + t
karolconkas = karolconkas.replace(" ", "")
t = t.replace(" ", "")
if t == karolconkas:
    print(t)
    print("palíndromo")
else:
    print(t)
    print("nao é palíndromo")