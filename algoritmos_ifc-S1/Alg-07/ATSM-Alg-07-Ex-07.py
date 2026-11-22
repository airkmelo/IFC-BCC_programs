import random 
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
def bingos2(k):
    #print(k.keys())
    l = list(k.values())
    print("B","I","N","G","O",sep="     ")
    for j in range(5):
        print(f"{l[0][j]:02}", l[1][j], l[2][j], l[3][j], l[4][j], sep="    ")
        
    return
def main():
    bingos2(randombingos())
main()