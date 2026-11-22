def tokenizacao(k):
    j = []
    t2 = ""
    t3 = ""
    for i in k:
        if i in "1234567890+-()*/^":
            if i in "/*^()":  
                j.append(i)   
            elif i in "+-":
                if j[-1] in "+-/*()^":
                    t2 += i
                else:
                    j.append(i)                
            elif i in "1234567890":
                if t2 != "":
                    t2 += i
                    j.append(t2)
                    t2 = ""
                else:
                    
                    if t3 != "":
                        j.append(t3)
                        t3 = ""
                    t3 += i
                   
                               
    return j
def main():
    op = input("Insira sua operação:")
    print(tokenizacao(op))
main()