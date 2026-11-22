def buscaReversa(d, v):
    tc = []
    for i, j in d.items():
        if j == v:
            tc.append(i)
    return tc
def main():
    #dic = dict(input("Insira um dicionário: ").split())
    #v = input("Insira o valor a ser buscado")
    dic = {"Nome": "Airk", "Idade": 20, "milhões de R$": 20, "Semestre no curso bcc": 1}
    v = 20
    print(buscaReversa(dic, v))
main()