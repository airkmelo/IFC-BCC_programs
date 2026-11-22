def fatorial(k):
    if k == 0:
        return 1
    else:
        return k * fatorial(k-1)

def main():
    x = int(input())
    print(fatorial(x))
main()
