def non_space_phr(l):
    k=[]
    for i in l:
        if i == " ":
            None
        else:
            k.append(i)
    return k

def rec_palin(phr):
    if len(phr)< 2:
        return True
    elif phr[0] == phr[-1]:
        phr=phr[1:-1]
        return rec_palin(phr) ## or return rec_palin(phr[1:-1])
    else:
        return False

def main():
    i = input()
    i2 = non_space_phr(i)
    print(rec_palin(i2))
main()