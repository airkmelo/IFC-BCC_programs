def cod_run_lenght(p):
    if len(p)==0:
        return []
    x=[]

    pal=p[0]
    co=p[1]
    for i in range(co):
        x.append(pal)
    return x + cod_run_lenght(p[2:])
            

def main():
    x = ["A", 12, "B", 4, "A",6, "B", 1]
    print(cod_run_lenght(x))
main()