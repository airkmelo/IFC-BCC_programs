#Sapphire_EdSheeran

print("Insira os números:")
a = int(input())
min = a
max = a
c = 0
x = 0
while c!= "" :
    c = input()

    if c!= "" :
        c = int(c)
        a=a+c
        if c > max:
            max = c
        if c < min:
            min = c

    x = x + 1
        
b = a/x
print(f"Média: {b} \nMaior número: {max}  \nMenor número: {min}")