#ATSM-Alg-042-Ex-06
i = " "
c = 0
while i != "" :
    i = input()
    if i != "":
        x = i.count("1")
        y = i.count("0")
        z = len(i)

        if len(i) != 8 or x + y != z :
            print("erro")
            c=1
if x%2 == 0 and c == 0 :
    print("Bit de paridade é 0")
elif x%2 != 0 and c == 0:
    print("Bit de paridade é 1")