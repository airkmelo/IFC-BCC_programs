def div(n):
    i = []
    for k in range(1, n):
        if n%k == 0:
            i.append(k)
    return i
def main():
    n = int(input("Insira seu numero: "))
    print("Divisores desse numero: ", div(n))
main()