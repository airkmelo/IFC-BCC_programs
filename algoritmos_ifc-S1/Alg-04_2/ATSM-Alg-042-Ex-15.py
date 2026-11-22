#ATSM-Alg-042-Ex-15

qoqo = int(input())
r = 0 
result = ""
while qoqo != 0 :

    r = qoqo % 2
    qoqo = qoqo // 2
    r = str(r)
    result = r + result

print(result)