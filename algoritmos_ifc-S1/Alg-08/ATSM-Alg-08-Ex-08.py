
def dec_bin_rec(n,fv: str):
    if n == 1:
        return "1" + fv
    elif n == 0:
        return "0" + fv
    
    if n != 0:
        r = n%2
        fv = str(r) + fv
        n=n//2
        return dec_bin_rec(n,fv)
    
def main():
    fv=""
    g=int(input())
    print(dec_bin_rec(g,fv))
main()