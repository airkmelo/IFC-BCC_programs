def countRange(j,max, min):
    y = []
    for i in j:
        if i >= min and i < max:
            y.append(i)
    return y

def main():
    a = input("Insira seus números em uma linha com espaço entre eles: ")
    a = a.split()
    mx= int(input("Insira o numero maximo:"))
    mn= int(input("Insira o numero minimo:"))

    a = [int(i) for i in a]
    
    print(countRange(a,mx,mn))

main()