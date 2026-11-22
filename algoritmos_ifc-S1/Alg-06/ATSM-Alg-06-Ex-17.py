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

def avl_post(y):
    y = infix_posfix(y)
    l = []
    for i in y:
        if i in "1234567890":
            l.append(int(i))
        else:
            lft = l[-1]  
            rgt = l[-2]
            del l[-1]
            del l[-1]
            v = eval(f"{lft} + {i} + {rgt}")
            l.append(v)
    return l[0]

def main():
    exp = input("Insira sua expressão: ")
    print("Expressão em posfix:", (infix_posfix(exp)))
    print("Teste da posfix:", avl_post(exp))
main()