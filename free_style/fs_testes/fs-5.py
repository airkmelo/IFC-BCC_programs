##cedulas e moedas

def tok():
    return

def main():

    a=float(input("Insira um número centenário: "))
    c = a //100 
    d = (a % 100 )//10
    u = d % 10 //1
    cent = round(a % 100 % 10 % 1, 2) 
    
    print(c * 100, d * 10 , u, cent)

main()