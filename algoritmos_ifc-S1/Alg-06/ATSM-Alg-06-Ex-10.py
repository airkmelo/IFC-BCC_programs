def form_list(l):
    x = 0
    t = ""
    c = len(l)
    for i in l:
        if x == (c-1):
           t = t + " e " + i
        elif x >= 1:
            t = t + ", " + i
        else:
            t = t + i
        x += 1
       
    return t
def main():
    p = []
    i = input("Quando quiser encerrar sua sequencia de palavras, aperte enter:")
    while i != "":
        p.append(i)
        i = input("Quando quiser encerrar sua sequencia de palavras, aperte enter:")
    print(form_list(p))
main()