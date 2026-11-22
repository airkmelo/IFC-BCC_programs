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
def main():
    op = input("Insira o operador:")
    print(precedencia(op))
    
main()