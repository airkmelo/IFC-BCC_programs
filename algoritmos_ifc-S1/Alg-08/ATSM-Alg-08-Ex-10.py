def dec_run_lenght(p):
    x=[]
    if len(p)<=1:
        x.append(p[0])
        x.append(1)
        return x
    pal=p[0]
    c=0
    while pal == p[c]:
        c+=1
    x.append(pal)
    x.append(c)

    return x + dec_run_lenght(p[c:])
            

def main():
    x = ['A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'B', 'B', 'B', 'B', 'A', 'A', 'A', 'A', 'A', 'A', 'B']
    
    print(dec_run_lenght(x)) 
main()