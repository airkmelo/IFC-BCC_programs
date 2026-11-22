def raiz_estimada_rec(n,est):
    if abs(est**2 - n) > 10**(-12):
        est = (est +(n/est))/2
        return raiz_estimada_rec(n,est)
    return est
def main():

    print(raiz_estimada_rec(4,1))
main()