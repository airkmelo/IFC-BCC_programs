def rep_word(p):
    s = set()

    for i in p:
        if i in s:
            return  False
        s.add(i)
    return True
    #op2:return len(p) == len(set(p))

def main():
    a = input()
    print(rep_word(a)) 
main()