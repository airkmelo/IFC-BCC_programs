def dec_bin_it(q):
    res = ""
    while q!= 0:
        r = q%2
        res = str(r) + res
        q = q//2

    return res

def main():
    x = int(input())
    print(dec_bin_it(x))
main()