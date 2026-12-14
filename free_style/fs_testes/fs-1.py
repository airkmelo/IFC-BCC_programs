def merc_things(n):
    m = {"banana":12, "abacate":20, "lasanha":20, "refri":7}
    a = m[n]
    return a
def main():
    i = " "
    c=0  
    while i != "" :
        i = input()
        
        if i != "":
            c += merc_things(i)
    print(c) 
main()