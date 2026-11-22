#ATSM-Alg-042-Ex-05
ag = " "
c = 0
while ag != "" :
    ag = input()
    if ag != "":
        ag = int(ag)
        if ag <= 2:
            c += 0
        elif 3 <=ag <= 12:
            c += 14
        elif ag >= 65 :
                c += 18
        else : 
             c += 23

print(f"Valor: {c:.2f}")