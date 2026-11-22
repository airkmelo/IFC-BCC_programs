import random as r
def sort_list():
    x = False
    while x == False:
        l=[1, 2, 3, 4, 5 , 6]
        pla = []
        for i in range(6):
            k = r.randint(1,60)
            l[i] = k
        
        for k in range(1, 61):
            cont= l.count(k)
            pla.append(cont)
        l.sort()
        pla.sort()
        if pla[-1] >= 2:
            None
        else:
            return l
def main():
    print(sort_list())
main()