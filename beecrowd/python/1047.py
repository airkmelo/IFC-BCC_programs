def times(a):
    a = [int(i) for i in a]
    s = a[0 : 2]
    e = a[2: ]

    if s[0] <= e[0] and s[1] <= e[1]:

        hrs = e[0] - s[0] 
        mns = e[1] - s[1] 
        if hrs == 0 and mns == 0:
            hrs = 24
    elif s[0]< e[0] and s[1] > e[1]:
            hrs = e[0] - s[0]  - 1
            mns = 60 - (s[1] - e[1])
    elif s[0]> e[0] and s[1] <= e[1]:
        hrs = 24 + e[0] - s[0]  
        mns = e[1] - s[1]
    elif s[0]> e[0] and s[1] >= e[1]:
         hrs = 24 + e[0] - s[0] -1
         mns = 60 -(s[1] - e[1])
    elif s[0] == e[0] and s[1]> e[1]:
         hrs = 23
         mns = 60 - (s[1] - e[1])
        
    x = [hrs, mns]
    return x

def main():

    
    b = input().split()
    x = times(b)

    print("O JOGO DUROU", x[0], "HORA(S) E", x[1], "MINUTO(S)")

main()

