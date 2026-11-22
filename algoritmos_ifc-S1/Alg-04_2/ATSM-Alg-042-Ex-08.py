#ATSM-Alg-042-Ex-08
msg = input("Insira a mensagem: \n")
d = int(input("Insira o deslocamento: \n"))
t = ""
for i in msg:
    ma = ord(i)
    if 97 <= ma <= 122:
        pa = (ma + d -97 )%26 + 97
        ma = chr(pa)
        t += ma
    elif 65 <= ma <= 90:
        pa = (ma + d - 65 )%26 + 65
        ma = chr(pa)
        t += ma
    elif chr(ord(i)) == " " :
        t = t + " "
    elif 48 <= ma <= 57 :
        l = chr(ma)
        t = t + l
print(t)