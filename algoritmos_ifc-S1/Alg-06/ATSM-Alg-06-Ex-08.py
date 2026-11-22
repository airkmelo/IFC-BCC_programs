def tk_out_pont(n):
    t = ""
    for i in n:
        if (97 <= ord(i) <= 122) or (65 <= ord(i) <= 90):
            t = t + i
        elif i == " ":
            t = t + " "
        
    return t

def main():
    i = input("Insira sua frase: ")
    print((tk_out_pont(i)).split())
main()

