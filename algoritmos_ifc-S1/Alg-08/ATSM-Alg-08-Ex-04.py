rep = {0:0,1:1}
def fib__memo(n):
    if n in rep:
        return rep[n]
    v = fib__memo(n-1)+fib__memo(n-2)
    rep[n]=v

    return v

def main():
    x = int(input())
    print(fib__memo(x))
    print(rep)
main()