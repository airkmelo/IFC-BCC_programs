#ATSM-Alg-042-Ex-14
#Sugar-Maroon510
no = input("Coloque seu valor me binário: ")
no = no[::-1]
x = 0
v = 0
for i in no:
    no = int(i)
    v = v + (2**x)*no
    x = x + 1
print(v)