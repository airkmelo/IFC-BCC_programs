#its_gonna_be-NSYNC

import random 

def rdm_numbrs():
    lv=[]
    for i in range(5):
        lv.append(random.randint(1,75))
    return lv
def randombingos():
    c = {"B":0, "I": 0, "N": 0, "G": 0, "O": 0}
    x=0
    l1=[]
    for i in c:
        for k in range(5):
            a = random.randint(1+x,15+x)
            l1.append(a)
        c[i]=l1
        l1=[]
        x += 15
    return c
def check_bingo(ex): 
    exl = list(ex.values())
    y=0
    #teste>decoluna
    for i in exl:
        for j in range(5):
            x = i[j]
            if x == 0:
                y +=1
        if y == 5:
            return True
        y = 0
    y=0
    #teste>delinha
    for i in range(5):
        for j in range(5):
            y += exl[j][i]
        if y == 0:
            return True
        y = 0
    y=0
    x=0
    #diag.norm
    for i in range(5):
        y+=exl[i][x]
        x+=1
    if y == 0:
        return True
    
    y=0
    x=-1
    #diag.inver
    for i in range(5):
        y+=exl[x][i]
        
        x+=-1
    if y == 0:
        return True
    
    return False
def put_numbrs_inbing(x,y):
    c = 0
    for i in x:
        for j in y.values():
            for k in j:
                if i == k:
                    j[c]=0
                c+=1
            c=0
    
    k = check_bingo(y)
    return k
def mkbingos(k):
    #print(k.keys())
    l = list(k.values())
    print("B","I","N","G","O",sep="     ")
    for j in range(5):
        print(f"{l[0][j]:02}", f"{l[1][j]:02}", f"{l[2][j]:02}", f"{l[3][j]:02}", f"{l[4][j]:02}", sep="    ")
def main():
    y = randombingos()
    x = rdm_numbrs()
    c=0
    c2=0
    t=0
    mx=0
    mn=None
    for i in range(1000):
        z = put_numbrs_inbing(x,y)
        
        if z == True:
            c+=1
            print(c)
            mkbingos(y)
            y=randombingos()
            t += c2
            if mx < c2:
                mx = c2
            elif mn is None or mn > c2:
                mn = c2
            c2=0

        x = rdm_numbrs()
        c2+=1
    t=t/c
    print(f"Máximo:{mx}, Mínimo:{mn}")
    print(f"Média: {t:.2f}")
    print(f"Quantidade de bingos feitos: {c}")
        
main()