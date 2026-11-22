#ATSM-Alg-042-Ex-13

v = int(input())

if v >= 2:
    while v > 2:
        if v%2 == 0:
            print(2)
            v = v/2
        elif v%3 == 0:
            print(3)
            v=v/3
        elif v%5 == 0:
            print(5)
            v = v /5
        elif v%7 == 0:
            print(7)
            v = v/7
else:
    print("erro")