#last_friday_night_KatyPerry

print("Insira os números:")

y = int(input())
min = y
max = y
x = 1
while x < 10 :
    a = int(input())

    y = y + a
    
    if a > max:
        max = a
    if a < min:
        min = a
    x += 1
    
b = y/10
print(f"Média: {b} \nMaior número: {max}  \nMenor número: {min}")