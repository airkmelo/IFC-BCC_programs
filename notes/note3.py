#Recursividade potenciação:
def potenci_rec(x,n):
    if n == 0:
        return 1 
    return x * potenci_rec(x, n-1)

def main():
    x = int(input())
    n = int(input())
    print (potenci_rec(x, n))
    
main()

#Recursividade fatorial:

def fatorial_rec(x):
    if x == 1:
        return 1
    return x * fatorial_rec(x-1)

def main():
    x = int(input())
    print (fatorial_rec(x))
    
main()

## Recursividade de palindromo:

def palindromo_rec(x):
    if len(x) == 1 or len(x) == 0: # or (if len(x)<=1:)
        return True
    if x[0] == x[-1] and palindromo_rec(x[1:-1]):
        return True
    else: 
        return False

#OU
#def palindromo_rec2(x):
#    return (len(x)==1 or len(x) == 0) or (x[0] == x [-1] and palindromo_rec2(x[1:-1]))

def main():
    x = input()
    print (palindromo_rec(x))
    
main()
    
#Iteratividade:
#for e while

## ex10-lista08:
def dec_run_length(p):
    if len(p) == 0:      # caso base
        return []

    valor = p[0]
    quantidade = p[1]

    x = []

    for i in range(quantidade):
        x.append(valor)

    return x + dec_run_length(p[2:])


def main():
    x = ["A", 12, "B", 4, "A", 6, "B", 1]

    print("Compactada:")
    print(x)

    print("Descompactada:")
    print(dec_run_length(x))

main()

## questao 10 lista 08 sem recursividade:

def dec_run_lenght(p):
    x=[]
    for i in range(len(p)):
        if i == 0 or p[i]!=t:
            if i != 0:
                x.append(c)
            c=1
            x.append(p[i])
            t = p[i]
            if len(p)==(i+1):
                x.append(1)
        else:
            c+=1
            
    return x
            

def main():
    x = ['A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'B', 'B', 'B', 'B', 'A', 'A', 'A', 'A', 'A', 'A', 'B']
    y = input().split()
    print(dec_run_lenght(x)) 
main()