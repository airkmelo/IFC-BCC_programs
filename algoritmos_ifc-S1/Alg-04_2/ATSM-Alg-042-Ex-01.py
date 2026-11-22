#ATSM-042-Ex-01.py

print("Insira valores:")
x = 0
ac = 0
i = None
while i != 0 :
    
    i = int(input())
    if i != 0:
        ac = ac + i
        x = x + 1

t = ac/x

print("Media:", t)