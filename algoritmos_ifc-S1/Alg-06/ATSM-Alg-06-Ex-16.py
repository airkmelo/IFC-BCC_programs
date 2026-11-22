def tokenizacao(k):
    j = []
    t2 = ""
    for i in k:
        if i in "123456789+-()*/^":
            if i in "/*^()":  
                j.append(i)   
            elif i in "+-":
                if j[-1] in "+-/*()^":
                    t2 += i
                else:
                    j.append(i)
            elif i in "123456789":
                if t2 != "":
                    t2 += i
                    j.append(t2)
                    t2 = ""
                else:
                    j.append(i)           
    return j

def precedencia(h):
    p=""
    if h == "+" or h == "-":
        p = 1
    elif h == "*" or h == "/":
        p = 2
    elif h == "^":
        p = 3
    else:
        p = -1
    return p

def infix_posfix(j):
    k = tokenizacao(j)
    op = []
    post = []
    for i in k:
        if i in "123456789":
            post.append(i)
            
        elif i in "+-/*^()":
            while op != []and op[-1] != "(" and precedencia(i)<precedencia(op[-1]):
                post.append(op[-1])
                del op[-1]
            op.append(i)
        elif i == "(":
            op.append(i)
        elif i == ")":
            while op[-1] != "(":
                post.append(op[-1])
                del op[-1]
            op.remove("(")
    while op != []:
        post.append(op[-1])
        del op[-1]

    return post
def main():
    a = input("Insira a expressão:")
    print(infix_posfix(a))
main()
