def div(n):
    i = []
    for k in range(1, n):
        if n%k == 0:
            i.append(k)
    return i

def perf_num(o):
    m = 0
    for i in (div(o)):
        m += i
    if m == o:
        return True
    else :
        return False
def main():
    i = int(input("Insira seu número: "))
    print(f"{i} é número perfeito: ", perf_num(i))
    for k in range(1, 10001):
        if perf_num(k)==True:
            print(f"{k} é número perfeito: True")
main()