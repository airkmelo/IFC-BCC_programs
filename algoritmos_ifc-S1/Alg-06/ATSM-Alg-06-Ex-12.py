def ord_not(l):
    ls = list(l)
    ls.sort()
    lsi = ls[::-1]
    if ls == l:
        return True
    elif l == lsi:
        return True
    else:
        return False
    
def main():
    pk = []
    s = int(input("Sua lista deve conter mais de um elemento:"))
    while s != "":
        pk.append(int(s))
        s = input("Se quiser encerrar o programa, aperte enter:")
    print(ord_not(pk))
main()